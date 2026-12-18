"""Targeted GPU verification suite (V1-V5) for the independent scientific audit.

Global context:
    Runs five discriminating, budget-capped verification experiments on the local
    GPU without modifying any frozen registered/amended file in ``design.json``
    or ``results/01..170``:
      V1: Resolve the Direct vs Direct-matched Gaussian invariance paradox
          (seeds 3-7 at LR 0.001 and 0.032 -> N=8 paired analysis).
      V2: Multi-seed tuned Dense (LR 0.008, seeds 1-2), Dense 1-gen prompt swap
          E23, and constant-prompt Dense 1-gen static control.
      V3: Previously unused, deduplicated 2,048-story TinyStories validation split
          evaluating frozen registered, tuned, extended, and dense checkpoints.
      V4: Staged reconstruction LR sweep (0.004, 0.008, 0.016) and tensor-balanced
          Stage 3 projection weighting diagnostic.
      V5: Confounder & reproducibility checks (V5a norm-gain weight decay,
          V5b multi-draw noise streams, V5c KV-cached vs uncached latency,
          V5d end-to-end training reproduction of run 04).

Local output:
    Saves per-experiment JSON artifacts under ``results/audit/`` and tracks total
    GPU wall-clock seconds in ``logs/audit-budget.json`` with a hard 110-minute cap.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import random
import time
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from dotenv import load_dotenv
from safetensors.torch import save_file
from tokenizers import Tokenizer

from hyperhyperllm import data as data_mod
from hyperhyperllm.evaluate import _donor, _kl, _noise, _perturb, _scores
from hyperhyperllm.model import (
    HEADS,
    Chain,
    Generator,
    _phase,
    decode,
    decoder_layout,
    decoder_sizes,
    normalized_mse,
    reconstruction_precision,
)
from hyperhyperllm.networks import load as load_registered
from hyperhyperllm.networks import materialize, targets
from hyperhyperllm.runtime import DEVICE, Monitor, sync
from hyperhyperllm.study import DATA, HOME, LOGS, RESULTS, RUNS
from hyperhyperllm.train import batch_loss, language, schedule

load_dotenv(Path.cwd() / ".env")
AUDIT_DIR = RESULTS / "audit"
AUDIT_CKPT = HOME / "audit_checkpoints"
AUDIT_DATA = HOME / "audit_data"
BUDGET_FILE = LOGS / "audit-budget.json"
BUDGET_CAP_SECONDS = 110 * 60  # Hard stop with 10 min safety margin inside 2h GPU cap.

BOOTSTRAP_SEED = 20261217
BOOTSTRAP_DRAWS = 10_000
# Two-sided 95% Student-t quantiles t(0.975, df) from NIST/SEMATECH Table 1.3.6.7.2:
# https://www.itl.nist.gov/div898/handbook/eda/section3/eda3672.htm
T975 = {
    2: 0.95 * math.sqrt(2.0 / (1.0 - 0.95**2)),  # 4.302652729911275
    3: 3.182446305284263,
    4: 2.7764451051977987,
    7: 2.3646242515927844,
    11: 2.200985160082949,
}


def _now() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


def _log(msg: str) -> None:
    LOGS.mkdir(exist_ok=True)
    line = f"[{_now()}] [audit-gpu] {msg}"
    print(line, flush=True)
    with (LOGS / "audit-verify.log").open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")


def _read_json(path: Path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


def _save_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def _charge_budget(seconds: float, tag: str) -> dict:
    ledger = _read_json(BUDGET_FILE, {"seconds": 0.0, "started": _now(), "events": []})
    ledger["seconds"] += float(seconds)
    ledger["updated"] = _now()
    ledger["events"].append({"tag": tag, "seconds": round(seconds, 2), "at": _now()})
    _save_json(BUDGET_FILE, ledger)
    return ledger


def _check_budget(tag: str) -> None:
    ledger = _read_json(BUDGET_FILE, {"seconds": 0.0})
    if ledger["seconds"] >= BUDGET_CAP_SECONDS:
        raise TimeoutError(f"Audit GPU budget cap ({BUDGET_CAP_SECONDS/60:.0f}m) reached before {tag}")


def _paired_bootstrap(
    diff: np.ndarray,
    count: np.ndarray,
    *,
    relative: bool = False,
) -> dict[str, float]:
    diff = np.asarray(diff, dtype=np.float64)
    count = np.asarray(count, dtype=np.float64)
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    out = []
    for _ in range(BOOTSTRAP_DRAWS // 100):
        idx = rng.integers(len(diff), size=(100, len(diff)))
        r = diff[idx].sum(axis=1) / count[idx].sum(axis=1)
        out.append(np.expm1(r) if relative else r)
    arr = np.concatenate(out)
    lo, hi = np.quantile(arr, [0.025, 0.975])
    point = diff.sum() / count.sum()
    return {
        "delta": float(math.expm1(point) if relative else point),
        "low": float(lo),
        "high": float(hi),
    }


def _seed_t(values: list[float]) -> dict[str, float]:
    v = np.asarray(values, dtype=np.float64)
    df = len(v) - 1
    mean = float(v.mean())
    sd = float(v.std(ddof=1))
    se = sd / math.sqrt(len(v))
    t_stat = mean / se if se > 0 else float("inf")
    half = T975[df] * se
    # Exact two-sided p-value via regularized incomplete beta / numerical integration for small df.
    # For df=2: p = 1 - |t|/sqrt(2 + t^2). For general integer df, Simpson integration of t PDF.
    if df == 2:
        p_val = 1.0 - abs(t_stat) / math.sqrt(2.0 + t_stat**2)
    else:
        # High-accuracy quadrature on [0, |t|] of Student-t density, P(|T| >= |t|) = 1 - 2 * integral_0^|t| f(x) dx.
        c = math.gamma(0.5 * (df + 1)) / (math.sqrt(df * math.pi) * math.gamma(0.5 * df))
        xs = np.linspace(0.0, abs(t_stat), 4001)
        ys = c * (1.0 + xs**2 / df) ** (-0.5 * (df + 1))
        cdf_half = float(np.trapezoid(ys, xs))
        p_val = max(0.0, min(1.0, 1.0 - 2.0 * cdf_half))
    return {
        "n": len(v),
        "df": df,
        "mean": mean,
        "sd": sd,
        "t_stat": float(t_stat),
        "p_two_sided": float(p_val),
        "low": float(mean - half),
        "high": float(mean + half),
    }


def _seed_everything(seed: int) -> None:
    torch.manual_seed(seed)
    np.random.seed(seed)
    random.seed(seed)


def _train_lm(
    cfg: dict,
    *,
    constant_prompt: bool = False,
    no_norm_decay: bool = False,
    micro: int = 32,
) -> tuple[torch.nn.Module, dict]:
    """Train a language model with exact parity to hyperhyperllm.train.train()."""
    _seed_everything(cfg["seed"])
    kw = {k: cfg[k] for k in ("levels", "generator", "large", "seed", "matched") if k in cfg}
    net = Chain(mode="static" if cfg["mode"] == "direct" else cfg["mode"], **kw).to(DEVICE)

    # For V5a: decouple weight decay on the 5 1D RMSNorm gain slices inside flat Direct.direct.
    norm_mask = None
    if no_norm_decay:
        assert cfg["levels"] == 0, "no_norm_decay applies to direct models"
        parts = []
        for shape in decoder_layout(cfg.get("large", False)).values():
            parts.append(torch.full((math.prod(shape),), 0.0 if len(shape) == 1 else 1.0, device=DEVICE))
        norm_mask = torch.cat(parts)
        opt = torch.optim.AdamW(net.parameters(), lr=cfg["lr"], weight_decay=0.0, fused=DEVICE.type == "cuda")
    else:
        opt = torch.optim.AdamW(net.parameters(), lr=cfg["lr"], weight_decay=0.01, fused=DEVICE.type == "cuda")

    stream = torch.as_tensor(data_mod.load(DATA, "train", cfg["seed"]), device=DEVICE, dtype=torch.long)
    budget = 2048
    monitor = Monitor()
    sync()
    t0 = time.monotonic()
    try:
        for step in range(1, budget + 1):
            lr_now = cfg["lr"] * schedule(step, budget)
            opt.param_groups[0]["lr"] = lr_now
            opt.zero_grad(set_to_none=True)
            rows = stream[(step - 1) * 32 : step * 32]
            if constant_prompt:
                # Replace only the conditioning prefix with a fixed constant prompt; decoder text unchanged.
                total = rows[:, 32:].ne(0).sum()
                fixed_cond = torch.ones((len(rows), 32), device=DEVICE, dtype=torch.long)
                for b in rows.split(micro):
                    _, third = net.generate_weights(fixed_cond[: len(b)])
                    logits = decode(b[:, :-1], third, large=cfg.get("large", False), last=False)
                    loss, _ = batch_loss(logits[:, 31:], b[:, 32:])
                    (loss / total).backward()
            else:
                language(cfg, net, rows, micro, train=True, trace=False)
            norm = torch.nn.utils.clip_grad_norm_(net.parameters(), 1.0, error_if_nonfinite=False)
            if not torch.isfinite(norm):
                raise ArithmeticError(f"Nonfinite grad at step {step}")
            if no_norm_decay:
                # Decoupled AdamW decay on 2D weights only (p *= 1 - lr * 0.01), leaving 1D RMSNorm gains undecayed.
                with torch.no_grad():
                    net.direct.mul_(1.0 - lr_now * 0.01 * norm_mask)
            opt.step()
        sync()
        elapsed = time.monotonic() - t0
    finally:
        hw = monitor.finish()
    net.eval()
    return net, {"seconds": elapsed, "hardware": hw, "params": sum(p.numel() for p in net.parameters())}


@torch.no_grad()
def _eval_lm(
    net: torch.nn.Module,
    rows: torch.Tensor,
    *,
    mode: str,
    swap: bool = False,
    constant_prompt: bool = False,
    micro: int = 32,
) -> dict:
    """Evaluate a non-token LM on any token tensor, returning per-story loss/count/correct arrays."""
    donor = _donor(rows) if swap else rows
    use = rows[:, 32:].ne(data_mod.PAD)
    losses, hits = [], []
    fixed = net.generate_weights(None)[1] if mode in ("direct", "static") else None
    for start in range(0, len(rows), micro):
        batch = rows[start : start + micro]
        if fixed is not None:
            w = fixed
        elif constant_prompt:
            cond = torch.ones((len(batch), 32), device=rows.device, dtype=torch.long)
            _, w = net.generate_weights(cond)
        else:
            _, w = net.generate_weights(donor[start : start + micro, :32])
        logits = decode(batch[:, :-1], w)[:, 31:]
        loss, hit = _scores(logits, batch[:, 32:])
        losses.append(loss)
        hits.append(hit)
    loss_all = torch.cat(losses)
    hit_all = torch.cat(hits)
    story_loss = loss_all.masked_fill(~use, 0).sum(1, dtype=torch.float64).cpu().numpy()
    story_count = use.sum(1).cpu().numpy().astype(np.float64)
    story_hit = hit_all.masked_fill(~use, 0).sum(1, dtype=torch.float64).cpu().numpy()
    n = int(story_count.sum())
    nll = float(story_loss.sum() / n)
    return {
        "nll": nll,
        "ppl": math.exp(nll),
        "accuracy": float(story_hit.sum() / n),
        "tokens": n,
        "stories": len(rows),
        "story_loss": story_loss,
        "story_count": story_count,
    }


def _load_registered_story_arrays(rid: str, label: str | None = None) -> tuple[np.ndarray, np.ndarray]:
    ev = _read_json(RESULTS / rid / "eval.json")
    if label is None:
        fn = next(
            ep["scores"]
            for k, ep in ev["endpoints"].items()
            if k[:3] in ("E02", "E03", "E09", "E14", "E16", "E21", "E22")
        )
    else:
        fn = label.replace(":", "-") + ".npz"
    with np.load(RESULTS / rid / fn) as z:
        return z["loss"].astype(np.float64), z["count"].astype(np.float64)


# ---------------------------------------------------------------------------
# V1: Direct vs Direct-matched across 8 seeds (0-2 registered + 3-7 fresh)
# ---------------------------------------------------------------------------
def run_v1(test_rows: torch.Tensor) -> dict:
    out_path = AUDIT_DIR / "v1_direct_matched.json"
    saved = _read_json(out_path, {"runs": {}})
    _log("=== V1: Direct vs Direct-matched N=8 seed resolution (LRs 0.001, 0.032) ===")

    # Populate registered seeds 0, 1, 2 from published files.
    reg_map = {
        ("0.001", 0, "direct"): "02",
        ("0.001", 0, "matched"): "03",
        ("0.001", 1, "direct"): "06",
        ("0.001", 1, "matched"): "07",
        ("0.001", 2, "direct"): "10",
        ("0.001", 2, "matched"): "11",
        ("0.032", 0, "direct"): "148",
        ("0.032", 0, "matched"): "149",
        ("0.032", 1, "direct"): "151",
        ("0.032", 1, "matched"): "152",
        ("0.032", 2, "direct"): "154",
        ("0.032", 2, "matched"): "155",
    }
    npz_dir = AUDIT_DIR / "v1_npz"
    npz_dir.mkdir(parents=True, exist_ok=True)
    for (lr_s, seed, arm), rid in reg_map.items():
        key = f"lr{lr_s}_s{seed}_{arm}"
        if key not in saved["runs"]:
            ev = _read_json(RESULTS / rid / "eval.json")
            saved["runs"][key] = {
                "source": f"registered:{rid}",
                "lr": float(lr_s),
                "seed": seed,
                "arm": arm,
                "nll": ev["nll"],
                "accuracy": ev["accuracy"],
            }

    # Train 5 new seeds (3, 4, 5, 6, 7) for both Direct and Direct-matched at LR 0.001 and 0.032.
    for lr in (0.001, 0.032):
        for seed in (3, 4, 5, 6, 7):
            for arm, matched in (("direct", False), ("matched", True)):
                key = f"lr{lr:g}_s{seed}_{arm}"
                if key in saved["runs"] and (npz_dir / f"{key}.npz").is_file():
                    continue
                _check_budget(f"V1 {key}")
                t0 = time.monotonic()
                cfg = {"mode": "direct", "levels": 0, "seed": seed, "lr": lr, "matched": matched}
                net, info = _train_lm(cfg)
                ev = _eval_lm(net, test_rows, mode="direct")
                np.savez_compressed(
                    npz_dir / f"{key}.npz",
                    loss=ev["story_loss"],
                    count=ev["story_count"],
                )
                elapsed = time.monotonic() - t0
                _charge_budget(elapsed, f"V1:{key}")
                saved["runs"][key] = {
                    "source": "audit_v1",
                    "lr": lr,
                    "seed": seed,
                    "arm": arm,
                    "nll": ev["nll"],
                    "accuracy": ev["accuracy"],
                    "seconds": round(info["seconds"], 2),
                    "vram_gib": info["hardware"].get("vram_gib"),
                }
                _save_json(out_path, saved)
                _log(f"V1 {key}: nll={ev['nll']:.5f} acc={ev['accuracy']:.4f} ({elapsed:.1f}s)")

    # Aggregate statistics for seeds 0-2 (registered), 3-7 (fresh), and 0-7 (all 8).
    summary = {}
    for lr_s in ("0.001", "0.032"):
        per_seed = []
        story_diffs = []
        counts = None
        for seed in range(8):
            kd, km = f"lr{lr_s}_s{seed}_direct", f"lr{lr_s}_s{seed}_matched"
            rd, rm = saved["runs"][kd], saved["runs"][km]
            per_seed.append({
                "seed": seed,
                "direct": rd["nll"],
                "matched": rm["nll"],
                "diff_direct_minus_matched": rd["nll"] - rm["nll"],
            })
            if seed < 3:
                ld, cd = _load_registered_story_arrays(reg_map[(lr_s, seed, "direct")])
                lm, cm = _load_registered_story_arrays(reg_map[(lr_s, seed, "matched")])
            else:
                with np.load(npz_dir / f"{kd}.npz") as zd, np.load(npz_dir / f"{km}.npz") as zm:
                    ld, cd = zd["loss"], zd["count"]
                    lm, cm = zm["loss"], zm["count"]
            assert np.array_equal(cd, cm)
            counts = cd
            story_diffs.append(ld - lm)
        all_diffs = [x["diff_direct_minus_matched"] for x in per_seed]
        summary[lr_s] = {
            "per_seed": per_seed,
            "registered_3seeds": _seed_t(all_diffs[:3]),
            "fresh_5seeds": _seed_t(all_diffs[3:]),
            "all_8seeds": _seed_t(all_diffs),
            "all_8seeds_story_bootstrap": _paired_bootstrap(np.mean(story_diffs, axis=0), counts),
            "direct_8seed_sd": float(np.std([x["direct"] for x in per_seed], ddof=1)),
            "matched_8seed_sd": float(np.std([x["matched"] for x in per_seed], ddof=1)),
        }
    saved["summary"] = summary
    _save_json(out_path, saved)
    return saved


# ---------------------------------------------------------------------------
# V2: Multi-seed tuned Dense (LR 0.008) + Dense 1-gen E23 swap + Static Dense
# ---------------------------------------------------------------------------
def run_v2(test_rows: torch.Tensor) -> dict:
    out_path = AUDIT_DIR / "v2_dense_multiseed.json"
    saved = _read_json(out_path, {"runs": {}, "swaps": {}})
    npz_dir = AUDIT_DIR / "v2_npz"
    npz_dir.mkdir(parents=True, exist_ok=True)
    AUDIT_CKPT.mkdir(parents=True, exist_ok=True)
    _log("=== V2: Multi-seed tuned Dense (LR 0.008) + Static control + Dense 1-gen E23 ===")

    # 1. Score E23 prompt swap on existing registered run 158 (Dense 1-gen, seed 0, LR 0.008).
    if "158-E23" not in saved["swaps"]:
        _check_budget("V2:158-E23")
        t0 = time.monotonic()
        net158 = load_registered(RUNS["158"])
        ev_base = _eval_lm(net158, test_rows, mode="prompt", swap=False)
        ev_swap = _eval_lm(net158, test_rows, mode="prompt", swap=True)
        diff_pair = (ev_swap["story_loss"] - ev_base["story_loss"]).reshape(-1, 2).sum(axis=1)
        cnt_pair = ev_base["story_count"].reshape(-1, 2).sum(axis=1)
        st = _paired_bootstrap(diff_pair, cnt_pair)
        saved["swaps"]["158-E23"] = {
            "id": "158",
            "levels": 1,
            "seed": 0,
            "lr": 0.008,
            "base_nll": ev_base["nll"],
            "swap_nll": ev_swap["nll"],
            **st,
            "raised": int((diff_pair > 0).sum()),
            "units": len(diff_pair),
        }
        elapsed = time.monotonic() - t0
        _charge_budget(elapsed, "V2:158-E23")
        _save_json(out_path, saved)
        _log(f"V2 158-E23 (Dense 1-gen seed 0): delta={st['delta']:+.5f} [{st['low']:+.5f},{st['high']:+.5f}] raised={saved['swaps']['158-E23']['raised']}/1024")

    # Record existing seed-0 runs 157 (Dense 2-gen) and 158 (Dense 1-gen).
    for levels, rid in ((2, "157"), (1, "158")):
        key = f"dense_L{levels}_s0"
        if key not in saved["runs"]:
            ev = _read_json(RESULTS / rid / "eval.json")
            saved["runs"][key] = {"source": f"registered:{rid}", "levels": levels, "seed": 0, "lr": 0.008, "nll": ev["nll"], "accuracy": ev["accuracy"]}
        if levels == 2 and "157-E23" not in saved["swaps"]:
            l_sw, _c_sw = _load_registered_story_arrays("157", "E23.0")
            l_ba, c_ba = _load_registered_story_arrays("157", "E21.0")
            dp = (l_sw - l_ba).reshape(-1, 2).sum(axis=1)
            cp = c_ba.reshape(-1, 2).sum(axis=1)
            st = _paired_bootstrap(dp, cp)
            saved["swaps"]["157-E23"] = {
                "id": "157",
                "levels": 2,
                "seed": 0,
                "lr": 0.008,
                **st,
                "raised": int((dp > 0).sum()),
                "units": len(dp),
            }

    # 2. Train seeds 1 and 2 of Dense 2-gen and Dense 1-gen at LR 0.008 + save checkpoints for V3 fresh split!
    for seed in (1, 2):
        for levels in (2, 1):
            key = f"dense_L{levels}_s{seed}"
            ckpt_file = AUDIT_CKPT / f"{key}.safetensors"
            if key in saved["runs"] and (npz_dir / f"{key}.npz").is_file() and ckpt_file.is_file():
                continue
            _check_budget(f"V2:{key}")
            t0 = time.monotonic()
            cfg = {"mode": "prompt", "levels": levels, "generator": "dense", "seed": seed, "lr": 0.008}
            net, info = _train_lm(cfg)
            save_file({k: v.detach().contiguous().cpu() for k, v in net.state_dict().items()}, str(ckpt_file))
            ev_base = _eval_lm(net, test_rows, mode="prompt", swap=False)
            ev_swap = _eval_lm(net, test_rows, mode="prompt", swap=True)
            np.savez_compressed(npz_dir / f"{key}.npz", loss=ev_base["story_loss"], count=ev_base["story_count"])
            dp = (ev_swap["story_loss"] - ev_base["story_loss"]).reshape(-1, 2).sum(axis=1)
            cp = ev_base["story_count"].reshape(-1, 2).sum(axis=1)
            st = _paired_bootstrap(dp, cp)
            saved["runs"][key] = {
                "source": "audit_v2",
                "levels": levels,
                "seed": seed,
                "lr": 0.008,
                "nll": ev_base["nll"],
                "accuracy": ev_base["accuracy"],
                "seconds": round(info["seconds"], 2),
                "vram_gib": info["hardware"].get("vram_gib"),
            }
            saved["swaps"][f"{key}-E23"] = {
                "id": key,
                "levels": levels,
                "seed": seed,
                "lr": 0.008,
                "base_nll": ev_base["nll"],
                "swap_nll": ev_swap["nll"],
                **st,
                "raised": int((dp > 0).sum()),
                "units": len(dp),
            }
            elapsed = time.monotonic() - t0
            _charge_budget(elapsed, f"V2:{key}")
            _save_json(out_path, saved)
            _log(f"V2 {key}: nll={ev_base['nll']:.5f} swap_delta={st['delta']:+.5f} ({elapsed:.1f}s)")

    # 3. Train constant-prompt Dense 1-gen control (seed 0, LR 0.008) to separate prompt use from Adam reparam.
    key = "dense_L1_s0_constprompt"
    if key not in saved["runs"] or not (npz_dir / f"{key}.npz").is_file():
        _check_budget(f"V2:{key}")
        t0 = time.monotonic()
        cfg = {"mode": "prompt", "levels": 1, "generator": "dense", "seed": 0, "lr": 0.008}
        net, info = _train_lm(cfg, constant_prompt=True)
        ev = _eval_lm(net, test_rows, mode="prompt", constant_prompt=True)
        np.savez_compressed(npz_dir / f"{key}.npz", loss=ev["story_loss"], count=ev["story_count"])
        saved["runs"][key] = {
            "source": "audit_v2",
            "levels": 1,
            "seed": 0,
            "lr": 0.008,
            "constant_prompt": True,
            "nll": ev["nll"],
            "accuracy": ev["accuracy"],
            "seconds": round(info["seconds"], 2),
        }
        elapsed = time.monotonic() - t0
        _charge_budget(elapsed, f"V2:{key}")
        _save_json(out_path, saved)
        _log(f"V2 {key} (static-prompt dense 1-gen): nll={ev['nll']:.5f} vs prompt-cond 158={saved['runs']['dense_L1_s0']['nll']:.5f} ({elapsed:.1f}s)")

    # 4. Compute 3-seed paired contrasts for Dense tuned (LR 0.008) vs Direct (0.016, 0.032) and Dense 2 vs Dense 1.
    def _arr(levels: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
        if seed == 0:
            return _load_registered_story_arrays("157" if levels == 2 else "158")
        with np.load(npz_dir / f"dense_L{levels}_s{seed}.npz") as z:
            return z["loss"], z["count"]

    d2_arrs = [_arr(2, s) for s in (0, 1, 2)]
    d1_arrs = [_arr(1, s) for s in (0, 1, 2)]
    dir16_arrs = [_load_registered_story_arrays(rid) for rid in ("120", "124", "128")]
    dir32_arrs = [_load_registered_story_arrays(rid) for rid in ("148", "151", "154")]
    counts = d1_arrs[0][1]

    def _contrast(a_list, b_list):
        diffs = [a[0] - b[0] for a, b in zip(a_list, b_list, strict=True)]
        vals = [float(d.sum() / counts.sum()) for d in diffs]
        return {
            **_paired_bootstrap(np.mean(diffs, axis=0), counts),
            "values": vals,
            "seed_interval": _seed_t(vals),
        }

    # Constant-prompt vs prompt-conditioned Dense 1-gen on seed 0.
    with np.load(npz_dir / "dense_L1_s0_constprompt.npz") as zc:
        const_l = zc["loss"]
    const_vs_prompt = _paired_bootstrap(const_l - d1_arrs[0][0], counts)
    const_vs_dir16 = _paired_bootstrap(const_l - dir16_arrs[0][0], counts)

    saved["summary"] = {
        "dense_2gen_008_mean_nll": float(np.mean([saved["runs"][f"dense_L2_s{s}"]["nll"] for s in (0, 1, 2)])),
        "dense_1gen_008_mean_nll": float(np.mean([saved["runs"][f"dense_L1_s{s}"]["nll"] for s in (0, 1, 2)])),
        "contrasts_3seed": {
            "Dense 2-gen minus Dense 1-gen (LR 0.008)": _contrast(d2_arrs, d1_arrs),
            "Dense 1-gen (0.008) minus Direct (0.016)": _contrast(d1_arrs, dir16_arrs),
            "Dense 1-gen (0.008) minus Direct (0.032)": _contrast(d1_arrs, dir32_arrs),
            "Dense 2-gen (0.008) minus Direct (0.016)": _contrast(d2_arrs, dir16_arrs),
        },
        "seed0_const_prompt_control": {
            "const_nll": saved["runs"]["dense_L1_s0_constprompt"]["nll"],
            "prompt_nll": saved["runs"]["dense_L1_s0"]["nll"],
            "direct16_nll": _read_json(RESULTS / "120" / "eval.json")["nll"],
            "const_minus_prompt": const_vs_prompt,
            "const_minus_direct16": const_vs_dir16,
        },
    }
    _save_json(out_path, saved)
    return saved


# ---------------------------------------------------------------------------
# V3: Fresh, deduplicated 2,048-story validation split evaluation
# ---------------------------------------------------------------------------
def _build_fresh_test_split() -> tuple[np.ndarray, dict]:
    """Select 2,048 brand-new TinyStories validation stories disjoint from train, dev, and test."""
    AUDIT_DATA.mkdir(parents=True, exist_ok=True)
    npy_path = AUDIT_DATA / "fresh_test.npy"
    man_path = AUDIT_DIR / "fresh_test_manifest.json"
    if npy_path.is_file() and man_path.is_file():
        return np.load(npy_path, allow_pickle=False), _read_json(man_path)

    _log("Building fresh 2,048-story deduplicated validation split from pinned TinyStories parquet...")
    tok = Tokenizer.from_file(str(DATA / "tokenizer.json"))
    tok.encode_special_tokens = True

    # Load all already-used story SHA-256 digests and decoded windows from train, dev, test.
    used_hashes: set[bytes] = set()
    for split in ("train", "dev", "test"):
        for line in (DATA / f"{split}.sha256").read_text(encoding="utf-8").splitlines():
            if line.strip():
                used_hashes.add(bytes.fromhex(line.strip()))

    used_win_hashes: set[bytes] = set()
    used_win_near = data_mod._Near()
    for split in ("train", "dev", "test"):
        arr = data_mod.load(DATA, split, seed=0)
        for batch_start in range(0, len(arr), 2048):
            dec = tok.decode_batch(arr[batch_start : batch_start + 2048].tolist())
            for txt in dec:
                used_win_hashes.add(data_mod._digest(txt))
                used_win_near.add(data_mod._shingles(txt))

    # Stream pinned official validation parquet shard, verify SHA-256 via data._stories.
    source = Path(os.getenv("TINYSTORIES_DIR", DATA.parent.parent / "shared" / "TinyStories")) / data_mod.REVISION
    # First index full-story shingles of existing dev+test (already in validation parquet!) and collect unused candidates.
    used_val_full_near = data_mod._Near()
    candidates: list[tuple[bytes, str]] = []
    counts = Counter()
    for text in data_mod._stories(source, "validation"):
        counts["val_rows"] += 1
        if not text or len(text.split(maxsplit=31)) < 32:
            counts["too_short"] += 1
            continue
        key = data_mod._digest(text)
        if key in used_hashes:
            counts["already_in_train_dev_test"] += 1
            used_val_full_near.add(data_mod._shingles(text))
            continue
        candidates.append((key, text))

    # Sort deterministically by ascending SHA-256 digest (same rule as data.py).
    candidates.sort(key=lambda x: (x[0], x[1]))
    selected_rows = []
    selected_keys = []
    fresh_full_near = data_mod._Near()
    fresh_win_near = data_mod._Near()
    seen_fresh = set()

    for key, text in candidates:
        if key in seen_fresh:
            counts["fresh_exact_dup"] += 1
            continue
        sh_full = data_mod._shingles(text)
        if used_val_full_near.contains(sh_full) or fresh_full_near.contains(sh_full):
            counts["fresh_full_near_dup"] += 1
            continue
        enc = tok.encode(text, add_special_tokens=False).ids
        row = data_mod._window(enc)
        if row[32] == data_mod.PAD:
            counts["window_short"] += 1
            continue
        vis = tok.decode(row)
        wkey = data_mod._digest(vis)
        wsh = data_mod._shingles(vis)
        if not wsh or wkey in used_win_hashes or used_win_near.contains(wsh) or fresh_win_near.contains(wsh):
            counts["window_overlap_excluded"] += 1
            continue
        seen_fresh.add(key)
        used_win_hashes.add(wkey)
        fresh_full_near.add(sh_full)
        fresh_win_near.add(wsh)
        selected_rows.append(row)
        selected_keys.append(key)
        if len(selected_rows) == 2048:
            break

    assert len(selected_rows) == 2048, f"Only found {len(selected_rows)} fresh stories"
    arr = np.asarray(selected_rows, dtype="<u2")
    np.save(npy_path, arr, allow_pickle=False)
    ids_bytes = b"".join(k.hex().encode() + b"\n" for k in selected_keys)
    (AUDIT_DATA / "fresh_test.sha256").write_bytes(ids_bytes)
    with npy_path.open("rb") as fh:
        npy_sha = hashlib.file_digest(fh, "sha256").hexdigest()
    manifest = {
        "created_utc": _now(),
        "source_revision": data_mod.REVISION,
        "stories": 2048,
        "targets": int(np.count_nonzero(arr[:, 32:])),
        "sha256": npy_sha,
        "story_ids_sha256": hashlib.sha256(ids_bytes).hexdigest(),
        "screening_counts": dict(counts),
        "disjoint_guarantee": "Exact SHA-256 and 5-word Jaccard < 0.8 (decoded windows vs train/dev/test, full stories vs dev/test/self).",
    }
    _save_json(man_path, manifest)
    _log(f"Built fresh_test: 2,048 stories, {manifest['targets']:,} targets, counts={dict(counts)}")
    return arr, manifest


def run_v3(v2_data: dict) -> dict:
    out_path = AUDIT_DIR / "v3_fresh_test.json"
    saved = _read_json(out_path, {"scores": {}})
    npz_dir = AUDIT_DIR / "v3_npz"
    npz_dir.mkdir(parents=True, exist_ok=True)
    _log("=== V3: Previously unused, deduplicated 2,048-story validation split evaluation ===")

    fresh_np, manifest = _build_fresh_test_split()
    fresh_rows = torch.as_tensor(fresh_np, device=DEVICE, dtype=torch.long)
    saved["manifest"] = manifest

    # Registered runs to evaluate on fresh_test:
    # Primary registered (01-12), tuned winners (106/110/114, 119/123/127, 120/124/128, 121/125/129),
    # extended Direct (148/151/154), and dense winners (157, 158).
    eval_ids = [
        "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12",
        "106", "110", "114", "119", "123", "127", "120", "124", "128", "121", "125", "129",
        "148", "151", "154", "157", "158",
    ]
    t0 = time.monotonic()
    ran_any = False
    for rid in eval_ids:
        if rid in saved["scores"] and (npz_dir / f"{rid}.npz").is_file():
            continue
        _check_budget(f"V3:{rid}")
        ran_any = True
        r = RUNS[rid]
        net = load_registered(r)
        ev = _eval_lm(net, fresh_rows, mode=r["mode"])
        np.savez_compressed(npz_dir / f"{rid}.npz", loss=ev["story_loss"], count=ev["story_count"])
        orig_nll = _read_json(RESULTS / rid / "eval.json")["nll"]
        saved["scores"][rid] = {
            "fresh_nll": ev["nll"],
            "fresh_accuracy": ev["accuracy"],
            "orig_test_nll": orig_nll,
            "fresh_minus_orig": ev["nll"] - orig_nll,
        }
        _save_json(out_path, saved)

    # Also evaluate V2 dense checkpoints (seeds 1 and 2 at LR 0.008) on fresh_test!
    from safetensors.torch import load_file
    for seed in (1, 2):
        for levels in (2, 1):
            key = f"dense_L{levels}_s{seed}"
            ckpt_file = AUDIT_CKPT / f"{key}.safetensors"
            if key in saved["scores"] and (npz_dir / f"{key}.npz").is_file():
                continue
            if not ckpt_file.is_file():
                continue
            ran_any = True
            net = Chain(mode="prompt", levels=levels, generator="dense", seed=seed).to(DEVICE)
            net.load_state_dict(load_file(str(ckpt_file), device=str(DEVICE)), strict=True)
            net.eval()
            ev = _eval_lm(net, fresh_rows, mode="prompt")
            np.savez_compressed(npz_dir / f"{key}.npz", loss=ev["story_loss"], count=ev["story_count"])
            orig_nll = v2_data["runs"][key]["nll"]
            saved["scores"][key] = {
                "fresh_nll": ev["nll"],
                "fresh_accuracy": ev["accuracy"],
                "orig_test_nll": orig_nll,
                "fresh_minus_orig": ev["nll"] - orig_nll,
            }
            _save_json(out_path, saved)

    if ran_any:
        elapsed = time.monotonic() - t0
        _charge_budget(elapsed, "V3:fresh_eval")
        _log(f"V3 fresh split scored in {elapsed:.1f}s")

    # Compute paired contrasts on fresh_test!
    def _load_f(key: str) -> tuple[np.ndarray, np.ndarray]:
        with np.load(npz_dir / f"{key}.npz") as z:
            return z["loss"], z["count"]

    def _fresh_contrast(ids_a: list[str], ids_b: list[str]) -> dict:
        pairs = [(_load_f(a), _load_f(b)) for a, b in zip(ids_a, ids_b, strict=True)]
        counts = pairs[0][0][1]
        diffs = [p[0][0] - p[1][0] for p in pairs]
        vals = [float(d.sum() / counts.sum()) for d in diffs]
        boot = _paired_bootstrap(np.mean(diffs, axis=0), counts)
        return {
            **boot,
            "values": vals,
            "seed_interval": _seed_t(vals),
            "verdict": (
                "supports lower NLL" if boot["high"] < 0
                else "contradicts lower NLL" if boot["low"] > 0
                else "inconclusive"
            ),
        }

    saved["contrasts"] = {
        "Registered Prompt (2 vs 1, 0.001)": _fresh_contrast(["01", "05", "09"], ["04", "08", "12"]),
        "Registered Prompt vs Direct (0.001)": _fresh_contrast(["01", "05", "09"], ["02", "06", "10"]),
        "Registered Prompt vs Matched (0.001)": _fresh_contrast(["01", "05", "09"], ["03", "07", "11"]),
        "Tuned Prompt (0.008 vs 0.016)": _fresh_contrast(["106", "110", "114"], ["119", "123", "127"]),
        "Tuned Prompt vs Direct (0.016)": _fresh_contrast(["106", "110", "114"], ["120", "124", "128"]),
        "Tuned Prompt vs Matched (0.016)": _fresh_contrast(["106", "110", "114"], ["121", "125", "129"]),
        "Extended Prompt vs Direct (0.032)": _fresh_contrast(["106", "110", "114"], ["148", "151", "154"]),
        "Extended Direct (0.032) minus Direct (0.016)": _fresh_contrast(["148", "151", "154"], ["120", "124", "128"]),
        "Dense 2-gen minus Dense 1-gen (0.008)": _fresh_contrast(
            ["157", "dense_L2_s1", "dense_L2_s2"], ["158", "dense_L1_s1", "dense_L1_s2"]
        ),
        "Dense 1-gen (0.008) minus Direct (0.016)": _fresh_contrast(
            ["158", "dense_L1_s1", "dense_L1_s2"], ["120", "124", "128"]
        ),
    }
    _save_json(out_path, saved)
    return saved


# ---------------------------------------------------------------------------
# V4: Staged reconstruction LR sweep & tensor-balanced projection weighting
# ---------------------------------------------------------------------------
def _eval_staged_target(
    r: dict,
    net: Generator,
    test_rows: torch.Tensor,
    orig_cache: dict[str, tuple[torch.Tensor, np.ndarray, np.ndarray]],
) -> list[dict]:
    """Evaluate every target identity of a staged generator on the registered test split."""
    tgt_mat, tgt_sizes = targets(r)
    prec = reconstruction_precision(tgt_mat, tgt_sizes)
    out = []
    use = test_rows[:, 32:].ne(data_mod.PAD)
    with torch.no_grad():
        raw_out = net()
        for idx, parent in enumerate(r["parents"]):
            direct_id = parent if r["levels"] == 1 else RUNS[parent]["parents"][0]
            w_rec = materialize(r, net, idx)
            orig_w, orig_story_loss, orig_story_count = orig_cache[direct_id]
            tgt_nmse = float(normalized_mse(raw_out[idx : idx + 1], tgt_mat[idx : idx + 1], tgt_sizes, prec))
            dec_nmse = float(normalized_mse(w_rec, orig_w[None], decoder_sizes()))
            losses, kls = [], []
            for start in range(0, len(test_rows), 32):
                b = test_rows[start : start + 32]
                lg_rec = decode(b[:, :-1], w_rec)[:, 31:]
                lg_org = decode(b[:, :-1], orig_w[None])[:, 31:]
                ls, _ = _scores(lg_rec, b[:, 32:])
                losses.append(ls)
                kls.append(_kl(lg_org, lg_rec))
            loss_all = torch.cat(losses)
            kl_all = torch.cat(kls)
            s_loss = loss_all.masked_fill(~use, 0).sum(1, dtype=torch.float64).cpu().numpy()
            s_cnt = use.sum(1).cpu().numpy().astype(np.float64)
            n = int(s_cnt.sum())
            nll = float(s_loss.sum() / n)
            kl_mean = float(kl_all.masked_fill(~use, 0).sum(dtype=torch.float64) / n)
            rel_ppl = _paired_bootstrap(s_loss - orig_story_loss, orig_story_count, relative=True)
            out.append({
                "target_index": idx,
                "parent": parent,
                "original_id": direct_id,
                "nll": nll,
                "ppl": math.exp(nll),
                "kl": kl_mean,
                "target_nmse": tgt_nmse,
                "decoder_nmse": dec_nmse,
                "amplification": dec_nmse / max(tgt_nmse, 1e-12),
                "rel_ppl_change": rel_ppl,
            })
    return out


def run_v4(test_rows: torch.Tensor) -> dict:
    out_path = AUDIT_DIR / "v4_staged_lr.json"
    saved = _read_json(out_path, {"runs": {}})
    _log("=== V4: Staged reconstruction LR & tensor-balanced projection diagnostic ===")

    # Cache originals (02, 06, 10) weights and test story losses.
    orig_cache = {}
    for oid in ("02", "06", "10"):
        orig_net = load_registered(RUNS[oid])
        sl, sc = _load_registered_story_arrays(oid)
        orig_cache[oid] = (orig_net.direct.detach(), sl, sc)

    specs = [
        # Stage 2 without shared seed-0 init (run 16: HN <- 06) across LRs
        ("s2_16_lr004", "16", 0.004, False),
        ("s2_16_lr008", "16", 0.008, False),
        ("s2_16_lr016", "16", 0.016, False),
        # Stage 3 3-target (run 18: HHN <- 15,16,17) across LRs
        ("s3_18_lr004", "18", 0.004, False),
        ("s3_18_lr008", "18", 0.008, False),
        ("s3_18_lr016", "18", 0.016, False),
        # Stage 3 single-target unaligned (run 40: HHN <- 16) across LRs
        ("s3_40_lr004", "40", 0.004, False),
        ("s3_40_lr008", "40", 0.008, False),
        # Tensor-balanced normalized MSE (equal 1/3 weight on codes, first, second)
        ("s3_18_lr001_balanced", "18", 0.001, True),
        ("s3_18_lr004_balanced", "18", 0.004, True),
        ("s3_40_lr004_balanced", "40", 0.004, True),
    ]

    for key, base_id, lr, balanced in specs:
        if key in saved["runs"]:
            continue
        _check_budget(f"V4:{key}")
        t0 = time.monotonic()
        r = dict(RUNS[base_id], lr=lr)
        tgt, sizes = targets(r)
        prec = reconstruction_precision(tgt, sizes)
        count = sum(decoder_sizes()) if r["levels"] == 1 else tgt.shape[-1]
        # Re-seed AFTER targets() loads parent checkpoints so initialization matches registered run exactly.
        _seed_everything(r["seed"])
        net = Generator(count, hidden=64, chunk=32, targets=len(r["parents"]), stage=r["levels"] + 1).to(DEVICE)
        opt = torch.optim.AdamW(net.parameters(), lr=lr, weight_decay=0.0, fused=DEVICE.type == "cuda")
        budget = 4096
        for step in range(1, budget + 1):
            opt.param_groups[0]["lr"] = lr * schedule(step, budget)
            opt.zero_grad(set_to_none=True)
            pred = net()
            if balanced:
                # Equal mean across parameter groups (codes, first, second) instead of scalar-count weighting.
                sq = (pred - tgt).square() * prec
                groups = sq.split(sizes, dim=-1)
                loss = sum(g.mean() for g in groups) / len(groups)
            else:
                loss = normalized_mse(pred, tgt, sizes, precision=prec)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(net.parameters(), 1.0, error_if_nonfinite=False)
            opt.step()
        sync()
        net.eval()
        eval_targets = _eval_staged_target(r, net, test_rows, orig_cache)
        elapsed = time.monotonic() - t0
        _charge_budget(elapsed, f"V4:{key}")
        saved["runs"][key] = {
            "base_run": base_id,
            "levels": r["levels"],
            "parents": r["parents"],
            "lr": lr,
            "tensor_balanced_loss": balanced,
            "final_train_loss": float(loss.detach()),
            "seconds": round(elapsed, 2),
            "targets": eval_targets,
            "passes_5pct_preservation": all(t["rel_ppl_change"]["high"] <= 0.05 for t in eval_targets),
        }
        _save_json(out_path, saved)
        ppls = ", ".join(f"{t['original_id']}:{t['rel_ppl_change']['delta']:+.1%}" for t in eval_targets)
        _log(f"V4 {key}: train_loss={float(loss.detach()):.6f} ppl_changes=[{ppls}] ({elapsed:.1f}s)")

    return saved


# ---------------------------------------------------------------------------
# V5: Confounders (V5a norm weight decay, V5b multi-draw noise, V5c KV latency, V5d repro)
# ---------------------------------------------------------------------------
@torch.no_grad()
def _decode_kv_cached(tokens_prompt: torch.Tensor, cont_tokens: torch.Tensor, flat_w3: torch.Tensor) -> torch.Tensor:
    """Standard KV-cached autoregressive decoding for a single batch-1 direct/prompt decoder.

    Algebraically identical to uncached decoding; numerically the logits agree to ~7e-6 in FP32 on CPU
    (results/audit/summary.json, v5c_kv_cache_latency).

    Mirrors model._Decoder exactly (Pre-RMSNorm, RoPE, 4 heads, GELU MLP, BF16 autocast on CUDA)
    while caching K and V tensors across steps 32..127 (valid whenever weights do not change per token).
    """
    layout = decoder_layout(False)
    sizes = decoder_sizes(False)
    w = {
        name: part.view(*shape)
        for (name, shape), part in zip(layout.items(), flat_w3[0].split(sizes), strict=True)
    }
    bf16 = flat_w3.is_cuda and flat_w3.dtype == torch.float32 and torch.cuda.is_bf16_supported()
    cos_all, sin_all = _phase(16, flat_w3.device, torch.float32)

    def _rot_at(h: torch.Tensor, start_pos: int) -> torch.Tensor:
        length = h.shape[-2]
        c = cos_all[start_pos : start_pos + length]
        s = sin_all[start_pos : start_pos + length]
        x, y = h[..., 0::2].float(), h[..., 1::2].float()
        return torch.stack((x * c - y * s, x * s + y * c), dim=-1).flatten(-2).to(h.dtype)

    k_cache = [None, None]
    v_cache = [None, None]
    out_logits = []

    def _step(toks: torch.Tensor, pos: int, causal: bool) -> torch.Tensor:
        x = F.embedding(toks, w["embedding"])
        b, l, width = x.shape
        for i in range(2):
            h = F.rms_norm(x, (width,), eps=1e-5) * w[f"attn_norm{i}"]
            q = F.linear(h, w[f"query{i}"]).view(b, l, HEADS, 16).transpose(1, 2)
            k = F.linear(h, w[f"key{i}"]).view(b, l, HEADS, 16).transpose(1, 2)
            v = F.linear(h, w[f"value{i}"]).view(b, l, HEADS, 16).transpose(1, 2)
            q = _rot_at(q, pos)
            k = _rot_at(k, pos)
            if k_cache[i] is None:
                k_cache[i], v_cache[i] = k, v
            else:
                k_cache[i] = torch.cat((k_cache[i], k), dim=2)
                v_cache[i] = torch.cat((v_cache[i], v), dim=2)
            ctx = F.scaled_dot_product_attention(q, k_cache[i], v_cache[i], is_causal=causal)
            x = x + F.linear(ctx.transpose(1, 2).reshape(b, l, width), w[f"out{i}"])
            h = F.rms_norm(x, (width,), eps=1e-5) * w[f"ff_norm{i}"]
            x = x + F.linear(F.gelu(F.linear(h, w[f"expand{i}"])), w[f"reduce{i}"])
        x_last = x[:, -1:]
        return F.linear(F.rms_norm(x_last, (width,), eps=1e-5) * w["norm"], w["vocab"])[:, 0]

    with torch.autocast("cuda", dtype=torch.bfloat16, enabled=bf16):
        # Prefill 32-token prompt (predicts token 32).
        out_logits.append(_step(tokens_prompt, 0, causal=True))
        # Decode 95 forced continuation steps (positions 32..126, predicting 33..127).
        for offset in range(cont_tokens.shape[1]):
            out_logits.append(_step(cont_tokens[:, offset : offset + 1], 32 + offset, causal=False))
    return torch.stack(out_logits, dim=1).to(flat_w3.dtype)


def run_v5(test_rows: torch.Tensor) -> dict:
    out_path = AUDIT_DIR / "v5_confounders.json"
    saved = _read_json(out_path, {})
    _log("=== V5: Norm weight-decay, multi-draw noise, KV-cached latency & repro check ===")

    # V5a: Direct without weight decay on 1D RMSNorm gains (seeds 0,1,2 at LR 0.016 and 0.032).
    if "v5a_norm_weight_decay" not in saved:
        res_5a = {}
        npz_dir = AUDIT_DIR / "v5_npz"
        npz_dir.mkdir(parents=True, exist_ok=True)
        for lr, reg_ids in ((0.016, ("120", "124", "128")), (0.032, ("148", "151", "154"))):
            rows_lr = []
            diffs_story = []
            counts = None
            for seed, rid in zip((0, 1, 2), reg_ids, strict=True):
                _check_budget(f"V5a:lr{lr}_s{seed}")
                t0 = time.monotonic()
                cfg = {"mode": "direct", "levels": 0, "seed": seed, "lr": lr}
                net, info = _train_lm(cfg, no_norm_decay=True)
                ev = _eval_lm(net, test_rows, mode="direct")
                elapsed = time.monotonic() - t0
                _charge_budget(elapsed, f"V5a:lr{lr}_s{seed}")
                orig_l, orig_c = _load_registered_story_arrays(rid)
                orig_nll = float(orig_l.sum() / orig_c.sum())
                diffs_story.append(ev["story_loss"] - orig_l)
                counts = orig_c
                rows_lr.append({
                    "seed": seed,
                    "ref_id": rid,
                    "no_norm_wd_nll": ev["nll"],
                    "orig_wd_nll": orig_nll,
                    "diff_no_norm_minus_orig": ev["nll"] - orig_nll,
                })
                _log(f"V5a lr={lr} s={seed}: no_norm_wd={ev['nll']:.5f} vs orig={orig_nll:.5f} (diff={ev['nll']-orig_nll:+.5f})")
            vals = [x["diff_no_norm_minus_orig"] for x in rows_lr]
            res_5a[str(lr)] = {
                "per_seed": rows_lr,
                "story_bootstrap": _paired_bootstrap(np.mean(diffs_story, axis=0), counts),
                "seed_interval": _seed_t(vals),
            }
        saved["v5a_norm_weight_decay"] = res_5a
        _save_json(out_path, saved)

    # V5b: Multi-draw Gaussian noise perturbation (10 draws on run 01 prompt; 3 draws on run 60 token).
    if "v5b_multidraw_noise" not in saved:
        _check_budget("V5b")
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        t0 = time.monotonic()
        res_5b = {}
        use = test_rows[:, 32:].ne(data_mod.PAD)
        for rid, n_draws in (("01", 10), ("60", 3)):
            r = RUNS[rid]
            net = load_registered(r)
            base_l, base_c = _load_registered_story_arrays(rid)
            base_nll = float(base_l.sum() / base_c.sum())
            per_level = {}
            for lvl_idx, lvl_name, sizes in (
                (0, "theta2_hn", [sum(decoder_sizes()), 2048, 2048]),
                (1, "theta3_decoder", decoder_sizes()),
            ):
                draw_deltas = []
                for d_i in range(n_draws):
                    d_t0 = time.monotonic()
                    stream_id = lvl_idx + 100 * d_i
                    noise = _noise(sizes, DEVICE, stream_id=stream_id)
                    losses = []
                    with torch.no_grad():
                        for start in range(0, len(test_rows), 32):
                            b = test_rows[start : start + 32]
                            if r["mode"] == "token":
                                outs = []
                                for pos in range(32, b.size(1)):
                                    w2, w3 = net.generate_weights(b[:, :pos])
                                    w_p = net.from_w2(_perturb(w2, noise)) if lvl_idx == 0 else _perturb(w3, noise)
                                    outs.append(decode(b[:, :pos], w_p, last=True))
                                lg = torch.stack(outs, dim=1)
                            else:
                                w2, w3 = net.generate_weights(b[:, :32])
                                w_p = net.from_w2(_perturb(w2, noise)) if lvl_idx == 0 else _perturb(w3, noise)
                                lg = decode(b[:, :-1], w_p)[:, 31:]
                            ls, _ = _scores(lg, b[:, 32:])
                            losses.append(ls)
                    s_loss = torch.cat(losses).masked_fill(~use, 0).sum(1, dtype=torch.float64).cpu().numpy()
                    delta_d = float(s_loss.sum() / base_c.sum() - base_nll)
                    draw_deltas.append(delta_d)
                    if r["mode"] == "token":
                        _log(f"V5b run={rid} {lvl_name} draw {d_i+1}/{n_draws}: delta={delta_d:+.5f} ({time.monotonic()-d_t0:.1f}s)")
                per_level[lvl_name] = {
                    "n_draws": n_draws,
                    "registered_draw0_delta": draw_deltas[0],
                    "draw_deltas": draw_deltas,
                    "mean": float(np.mean(draw_deltas)),
                    "sd": float(np.std(draw_deltas, ddof=1)),
                    "min": float(min(draw_deltas)),
                    "max": float(max(draw_deltas)),
                }
            res_5b[rid] = per_level
            del net
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
        elapsed = time.monotonic() - t0
        _charge_budget(elapsed, "V5b:multidraw_noise")
        saved["v5b_multidraw_noise"] = res_5b
        _save_json(out_path, saved)
        _log(f"V5b multi-draw noise done in {elapsed:.1f}s")

    # V5c: Fair KV-cached vs uncached batch-1 latency (3 warmups + 32 traces).
    if "v5c_kv_cache_latency" not in saved:
        _check_budget("V5c")
        t0 = time.monotonic()
        dev_np = data_mod.load(DATA, "dev")
        trace = torch.as_tensor(dev_np[dev_np[:, -1] != 0][:1], device=DEVICE, dtype=torch.long)
        prompt_t = trace[:, :32]
        cont_t = trace[:, 32:127]

        # Numerically verify KV-cached decoder matches uncached decode() on run 02.
        net02 = load_registered(RUNS["02"])
        net01 = load_registered(RUNS["01"])
        net60 = load_registered(RUNS["60"])
        with torch.no_grad():
            w02 = net02.generate_weights(None)[1]
            ref_logits = decode(trace[:, :-1], w02)[:, 31:]
            kv_logits = _decode_kv_cached(prompt_t, cont_t, w02)
            kv_max_diff = float((ref_logits - kv_logits).abs().max())
            # Also verify FP32-exact equivalence by disabling autocast on CPU.
            ref_cpu = decode(trace[:, :-1].cpu(), w02.cpu())[:, 31:]
            kv_cpu = _decode_kv_cached(prompt_t.cpu(), cont_t.cpu(), w02.cpu())
            kv_cpu_max_diff = float((ref_cpu - kv_cpu).abs().max())

        def _bench(fn) -> dict:
            times = []
            for it in range(35):
                sync()
                mat_s, dec_s = fn()
                sync()
                if it >= 3:
                    times.append([mat_s, dec_s])
            arr = np.asarray(times)
            return {
                "mat_median_ms": float(np.median(arr[:, 0]) * 1000.0),
                "dec_median_ms": float(np.median(arr[:, 1]) * 1000.0),
                "total_median_ms": float(np.median(arr.sum(axis=1)) * 1000.0),
                "total_p95_ms": float(np.percentile(arr.sum(axis=1), 95) * 1000.0),
                "tokens_per_second_total": float(96.0 / np.median(arr.sum(axis=1))),
                "tokens_per_second_decode_only": float(96.0 / np.median(arr[:, 1])),
            }

        @torch.no_grad()
        def _direct_kv():
            s0 = time.perf_counter()
            w = net02.generate_weights(None)[1]
            sync()
            s1 = time.perf_counter()
            _decode_kv_cached(prompt_t, cont_t, w)
            sync()
            return s1 - s0, time.perf_counter() - s1

        @torch.no_grad()
        def _direct_uncached():
            s0 = time.perf_counter()
            w = net02.generate_weights(None)[1]
            sync()
            s1 = time.perf_counter()
            for t in range(32, 128):
                decode(trace[:, :t], w, last=True)
            sync()
            return s1 - s0, time.perf_counter() - s1

        @torch.no_grad()
        def _prompt_kv():
            s0 = time.perf_counter()
            w = net01.generate_weights(prompt_t)[1]
            sync()
            s1 = time.perf_counter()
            _decode_kv_cached(prompt_t, cont_t, w)
            sync()
            return s1 - s0, time.perf_counter() - s1

        @torch.no_grad()
        def _token_uncached():
            s0 = time.perf_counter()
            w = net60.generate_weights(prompt_t)[1]
            sync()
            s1 = time.perf_counter()
            for t in range(32, 128):
                if t > 32:
                    w = net60.generate_weights(trace[:, :t])[1]
                decode(trace[:, :t], w, last=True)
            sync()
            return s1 - s0, time.perf_counter() - s1

        res_5c = {
            "kv_vs_uncached_bf16_max_logit_diff": kv_max_diff,
            "kv_vs_uncached_fp32_cpu_max_logit_diff": kv_cpu_max_diff,
            "direct_02_kv_cached": _bench(_direct_kv),
            "direct_02_uncached": _bench(_direct_uncached),
            "prompt_01_kv_cached": _bench(_prompt_kv),
            "token_60_uncached": _bench(_token_uncached),
        }
        elapsed = time.monotonic() - t0
        _charge_budget(elapsed, "V5c:kv_latency")
        saved["v5c_kv_cache_latency"] = res_5c
        _save_json(out_path, saved)
        _log(
            f"V5c KV latency: direct_kv={res_5c['direct_02_kv_cached']['total_median_ms']:.1f}ms "
            f"({res_5c['direct_02_kv_cached']['tokens_per_second_total']:.0f} tok/s), "
            f"prompt_kv={res_5c['prompt_01_kv_cached']['total_median_ms']:.1f}ms, "
            f"direct_uncached={res_5c['direct_02_uncached']['total_median_ms']:.1f}ms, "
            f"token_uncached={res_5c['token_60_uncached']['total_median_ms']:.1f}ms "
            f"(kv_fp32_diff={kv_cpu_max_diff:.2e})"
        )

    # V5d: Clean end-to-end training & evaluation reproduction spot-check of registered run 04.
    if "v5d_reproduction_run04" not in saved:
        _check_budget("V5d")
        t0 = time.monotonic()
        r04 = RUNS["04"]
        net, info = _train_lm(r04)
        ev = _eval_lm(net, test_rows, mode=r04["mode"])
        pub_ev = _read_json(RESULTS / "04" / "eval.json")
        pub_net = load_registered(r04)
        max_w_diff = max(
            float((p1.detach() - p2.detach()).abs().max())
            for p1, p2 in zip(net.parameters(), pub_net.parameters(), strict=True)
        )
        elapsed = time.monotonic() - t0
        _charge_budget(elapsed, "V5d:repro_04")
        saved["v5d_reproduction_run04"] = {
            "published_nll": pub_ev["nll"],
            "reproduced_nll": ev["nll"],
            "nll_diff": ev["nll"] - pub_ev["nll"],
            "max_parameter_abs_diff": max_w_diff,
            "seconds": round(info["seconds"], 2),
        }
        _save_json(out_path, saved)
        _log(f"V5d repro run 04: diff={ev['nll']-pub_ev['nll']:+.2e}, max_w_diff={max_w_diff:.2e} ({elapsed:.1f}s)")

    return saved


# ---------------------------------------------------------------------------
# V4b: End-to-end tuned Staged Reconstruction (Stage 2 LR=0.016, independent
#      unshared seeds 10,11,12 -> Stage 3 HHN LR=0.016, seed 13)
# ---------------------------------------------------------------------------
def run_v4b(test_rows: torch.Tensor) -> dict:
    """Test whether the full two-stage reconstruction pipeline passes +5% PPL preservation
    on all three targets A/B/C with strictly unshared initial seeds once LR is tuned to 0.016.
    """
    out_path = AUDIT_DIR / "v4b_staged_e2e.json"
    saved = _read_json(out_path, {})
    if saved.get("stage3") and saved.get("stage2"):
        return saved
    _log("=== V4b: End-to-end tuned Stage 2 -> Stage 3 reconstruction (LR=0.016, unshared seeds) ===")
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    use = test_rows[:, 32:].ne(data_mod.PAD)
    orig_ids = ("02", "06", "10")
    orig_weights = {oid: load_registered(RUNS[oid]).direct.detach() for oid in orig_ids}
    orig_arrays = {oid: _load_registered_story_arrays(oid) for oid in orig_ids}
    dec_sizes = decoder_sizes()

    # Step 1: Train three Stage 2 HNs at LR=0.016 with independent seeds 10, 11, 12 (never 0, 1, 2).
    stage2_nets = {}
    stage2_res = {}
    for oid, s2_seed in zip(orig_ids, (10, 11, 12), strict=True):
        _check_budget(f"V4b:s2_{oid}")
        t0 = time.monotonic()
        target = orig_weights[oid].unsqueeze(0)
        precision = reconstruction_precision(target, dec_sizes)
        _seed_everything(s2_seed)
        net = Generator(sum(dec_sizes), hidden=64, chunk=32, targets=1, stage=2).to(DEVICE)
        opt = torch.optim.AdamW(net.parameters(), lr=0.016, weight_decay=0.0, fused=DEVICE.type == "cuda")
        budget = 4096
        for step in range(1, budget + 1):
            opt.param_groups[0]["lr"] = 0.016 * schedule(step, budget)
            opt.zero_grad(set_to_none=True)
            loss = normalized_mse(net(), target, dec_sizes, precision=precision)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(net.parameters(), 1.0, error_if_nonfinite=False)
            opt.step()
        sync()
        elapsed = time.monotonic() - t0
        _charge_budget(elapsed, f"V4b:s2_{oid}")
        net.eval()
        stage2_nets[oid] = net

        with torch.no_grad():
            w_rec = net()[0:1]
            dec_nmse = float(normalized_mse(w_rec[0], orig_weights[oid], dec_sizes))
            losses, kls, agrees = [], [], []
            for start in range(0, len(test_rows), 32):
                b = test_rows[start : start + 32]
                lg = decode(b[:, :-1], w_rec)[:, 31:]
                ref_lg = decode(b[:, :-1], orig_weights[oid][None])[:, 31:]
                ls, _ = _scores(lg, b[:, 32:])
                losses.append(ls)
                kls.append(_kl(ref_lg, lg))
                agrees.append(ref_lg.argmax(-1).eq(lg.argmax(-1)))
            sl = torch.cat(losses).masked_fill(~use, 0).sum(1, dtype=torch.float64).cpu().numpy()
            sc = use.sum(1).cpu().numpy().astype(np.float64)
            kl_val = float((torch.cat(kls) * use).sum() / use.sum())
            agree_val = float((torch.cat(agrees) & use).sum() / use.sum())
            nll = float(sl.sum() / sc.sum())
            orig_l, orig_c = orig_arrays[oid]
            rel_ppl = _paired_bootstrap(sl - orig_l, orig_c, relative=True)
        stage2_res[oid] = {
            "seed": s2_seed,
            "lr": 0.016,
            "final_train_loss": float(loss.detach()),
            "seconds": round(elapsed, 2),
            "nll": nll,
            "ppl": math.exp(nll),
            "kl": kl_val,
            "agreement": agree_val,
            "decoder_nmse": dec_nmse,
            "rel_ppl_change": rel_ppl,
            "passes_5pct": rel_ppl["high"] <= 0.05,
        }
        _log(f"V4b Stage 2 ({oid}, seed={s2_seed}, lr=0.016): ppl_change={rel_ppl['delta']:+.3%} kl={kl_val:.5f} nmse={dec_nmse:.2e} ({elapsed:.1f}s)")

    # Step 2: Freeze the three tuned Stage 2 HNs and train one 3-target Stage 3 HHN (seed=13, lr=0.016).
    _check_budget("V4b:s3_hhn")
    t0 = time.monotonic()
    hn_rows = [torch.cat([p.detach().reshape(-1) for p in stage2_nets[oid].parameters()]) for oid in orig_ids]
    hn_target = torch.stack(hn_rows)
    hn_sizes = [p.numel() for p in stage2_nets["02"].parameters()]
    hn_precision = reconstruction_precision(hn_target, hn_sizes)
    _seed_everything(13)
    hhn = Generator(hn_target.shape[1], hidden=64, chunk=32, targets=3, stage=3, target_hidden=64, target_chunk=32).to(DEVICE)
    opt = torch.optim.AdamW(hhn.parameters(), lr=0.016, weight_decay=0.0, fused=DEVICE.type == "cuda")
    budget = 4096
    for step in range(1, budget + 1):
        opt.param_groups[0]["lr"] = 0.016 * schedule(step, budget)
        opt.zero_grad(set_to_none=True)
        loss = normalized_mse(hhn(), hn_target, hn_sizes, precision=hn_precision)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(hhn.parameters(), 1.0, error_if_nonfinite=False)
        opt.step()
    sync()
    elapsed = time.monotonic() - t0
    _charge_budget(elapsed, "V4b:s3_hhn")
    hhn.eval()

    # Materialize all 3 decoders from ONLY the Stage 3 HHN and evaluate full 3x3 KL matrix & preservation.
    r18_cfg = dict(RUNS["18"])
    stage3_targets = []
    with torch.no_grad():
        hhn_out = hhn()
        for idx, oid in enumerate(orig_ids):
            w_rec = materialize(r18_cfg, hhn, idx)
            hn_nmse = float(normalized_mse(hhn_out[idx : idx + 1], hn_target[idx : idx + 1], hn_sizes, precision=hn_precision))
            dec_nmse = float(normalized_mse(w_rec[0], orig_weights[oid], dec_sizes))
            losses = []
            kl_tot = {k: 0.0 for k in orig_ids}
            agree_tot = {k: 0.0 for k in orig_ids}
            for start in range(0, len(test_rows), 32):
                b = test_rows[start : start + 32]
                mask = use[start : start + 32]
                lg = decode(b[:, :-1], w_rec)[:, 31:]
                ls, _ = _scores(lg, b[:, 32:])
                losses.append(ls)
                for k in orig_ids:
                    ref_lg = decode(b[:, :-1], orig_weights[k][None])[:, 31:]
                    kl_tot[k] += float((_kl(ref_lg, lg) * mask).sum())
                    agree_tot[k] += float((ref_lg.argmax(-1).eq(lg.argmax(-1)) & mask).sum())
            sl = torch.cat(losses).masked_fill(~use, 0).sum(1, dtype=torch.float64).cpu().numpy()
            sc = use.sum(1).cpu().numpy().astype(np.float64)
            n_tok = float(use.sum())
            nll = float(sl.sum() / sc.sum())
            orig_l, orig_c = orig_arrays[oid]
            rel_ppl = _paired_bootstrap(sl - orig_l, orig_c, relative=True)
            stage3_targets.append({
                "target_index": idx,
                "original_id": oid,
                "nll": nll,
                "ppl": math.exp(nll),
                "hn_nmse": hn_nmse,
                "decoder_nmse": dec_nmse,
                "amplification": dec_nmse / max(hn_nmse, 1e-18),
                "vs_original_kl": {k: kl_tot[k] / n_tok for k in orig_ids},
                "vs_original_agreement": {k: agree_tot[k] / n_tok for k in orig_ids},
                "rel_ppl_change": rel_ppl,
                "passes_5pct": rel_ppl["high"] <= 0.05,
            })

    verdict = (
        "preserved"
        if all(t["rel_ppl_change"]["high"] <= 0.05 for t in stage3_targets)
        else "contradicted"
        if any(t["rel_ppl_change"]["low"] > 0.05 for t in stage3_targets)
        else "inconclusive"
    )
    saved = {
        "stage2": stage2_res,
        "stage3": {
            "seed": 13,
            "lr": 0.016,
            "final_train_loss": float(loss.detach()),
            "seconds": round(elapsed, 2),
            "targets": stage3_targets,
            "verdict": verdict,
        },
    }
    _save_json(out_path, saved)
    ppl_s = ", ".join(f"{t['original_id']}:{t['rel_ppl_change']['delta']:+.3%}" for t in stage3_targets)
    _log(f"V4b Stage 3 E2E (lr=0.016, unshared seeds): verdict={verdict}, ppl_changes=[{ppl_s}] ({elapsed:.1f}s)")
    return saved


# ---------------------------------------------------------------------------
# V1b: Root-cause resolution of the Direct vs Direct-matched paradox
# ---------------------------------------------------------------------------
def _layer_rms(flat: torch.Tensor) -> dict[str, float]:
    layout = list(decoder_layout(False).keys())
    sizes = decoder_sizes(False)
    parts = flat.detach().cpu().split(sizes)
    return {
        nm: float(parts[layout.index(nm)].square().mean().sqrt())
        for nm in ("embedding", "query0", "key0", "out0", "value1", "reduce1", "vocab")
    }


def _train_custom_direct(init_vec: torch.Tensor, data_seed: int, lr: float) -> tuple[torch.nn.Module, dict]:
    """Train a Direct Chain starting from an arbitrary flat (229696,) FP32 weight vector."""
    _seed_everything(data_seed)
    net = Chain(mode="static", levels=0, seed=data_seed, matched=False).to(DEVICE)
    with torch.no_grad():
        net.direct.copy_(init_vec.to(DEVICE))
    opt = torch.optim.AdamW(net.parameters(), lr=lr, weight_decay=0.01, fused=DEVICE.type == "cuda")
    stream = torch.as_tensor(data_mod.load(DATA, "train", data_seed), device=DEVICE, dtype=torch.long)
    cfg = {"mode": "direct", "levels": 0, "seed": data_seed, "lr": lr}
    sync()
    t0 = time.monotonic()
    for step in range(1, 2049):
        opt.param_groups[0]["lr"] = lr * schedule(step, 2048)
        opt.zero_grad(set_to_none=True)
        language(cfg, net, stream[(step - 1) * 32 : step * 32], 32, train=True, trace=False)
        norm = torch.nn.utils.clip_grad_norm_(net.parameters(), 1.0, error_if_nonfinite=False)
        if not torch.isfinite(norm):
            raise ArithmeticError(f"Nonfinite grad at step {step}")
        opt.step()
    sync()
    elapsed = time.monotonic() - t0
    net.eval()
    return net, {"seconds": elapsed}


def run_v1b(test_rows: torch.Tensor, v1: dict) -> dict:
    """Disentangle why Direct vs Direct-matched went 8/8 at LR=0.001 and 7/8 reversed at LR=0.032.

    Tests two orthogonal hypotheses:
      Part A (seeds 0-3, LR 0.001 & 0.032):
        - direct_indep: Direct with independent PyTorch seed (seed + 1000) on same data order.
        - direct_numpy_ortho: center + scale * (Z_d @ O_np) using Haar-uniform NumPy QR orthogonal O_np.
      Part B (4 brand-new seeds 8-11, LR 0.001 & 0.032):
        - Fresh Direct vs Direct-matched pairs (expanding total sample to N=12 seeds) plus final layer RMS.
    """
    from hyperhyperllm.model import _decoder_stats

    out_path = AUDIT_DIR / "v1b_paradox_resolution.json"
    saved = _read_json(out_path, {"part_a": {}, "part_b": {}})
    _log("=== V1b: Direct vs Direct-matched paradox resolution (Part A controls + Part B seeds 8-11) ===")
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    center, scale = _decoder_stats(False)

    # Part A: seeds 0..3 at LR 0.001 and 0.032 -> direct_indep and direct_numpy_ortho
    for lr in (0.001, 0.032):
        for seed in (0, 1, 2, 3):
            for variant in ("direct_indep", "direct_numpy_ortho"):
                key = f"lr{lr:g}_s{seed}_{variant}"
                if key in saved["part_a"]:
                    continue
                _check_budget(f"V1b:{key}")
                t0 = time.monotonic()
                if variant == "direct_indep":
                    init_vec = Chain(mode="static", levels=0, seed=seed + 1000, matched=False).direct.detach().clone()
                else:
                    # Haar-uniform orthogonal 32x32 matrix via Mezzadri (2007) QR with positive R diagonal:
                    # https://arxiv.org/abs/math-ph/0609050
                    rng = np.random.default_rng(7000 + seed)
                    mat = rng.standard_normal((32, 32))
                    q_mat, r_mat = np.linalg.qr(mat)
                    signs = np.sign(np.diag(r_mat))
                    signs[signs == 0] = 1.0
                    o_np = torch.from_numpy((q_mat * signs).astype(np.float32))
                    wd = Chain(mode="static", levels=0, seed=seed, matched=False).direct.detach()
                    zd = ((wd - center) / scale).view(-1, 32)
                    init_vec = center + scale * (zd @ o_np).flatten()
                net, info = _train_custom_direct(init_vec, seed, lr)
                ev = _eval_lm(net, test_rows, mode="direct")
                rms = _layer_rms(net.direct)
                elapsed = time.monotonic() - t0
                _charge_budget(elapsed, f"V1b:{key}")
                saved["part_a"][key] = {
                    "lr": lr,
                    "seed": seed,
                    "variant": variant,
                    "nll": ev["nll"],
                    "accuracy": ev["accuracy"],
                    "layer_rms": rms,
                    "seconds": round(info["seconds"], 2),
                }
                _save_json(out_path, saved)
                _log(f"V1b {key}: nll={ev['nll']:.5f} query0={rms['query0']:.4f} vocab={rms['vocab']:.4f} ({elapsed:.1f}s)")
                del net
                if torch.cuda.is_available():
                    torch.cuda.empty_cache()

    # Part B: 4 fresh seeds 8, 9, 10, 11 of Direct vs Direct-matched at LR 0.001 and 0.032 (total N=12).
    for lr in (0.001, 0.032):
        for seed in (8, 9, 10, 11):
            for arm, matched in (("direct", False), ("matched", True)):
                key = f"lr{lr:g}_s{seed}_{arm}"
                if key in saved["part_b"]:
                    continue
                _check_budget(f"V1b:{key}")
                t0 = time.monotonic()
                cfg = {"mode": "direct", "levels": 0, "seed": seed, "lr": lr, "matched": matched}
                net, info = _train_lm(cfg)
                ev = _eval_lm(net, test_rows, mode="direct")
                rms = _layer_rms(net.direct)
                elapsed = time.monotonic() - t0
                _charge_budget(elapsed, f"V1b:{key}")
                saved["part_b"][key] = {
                    "lr": lr,
                    "seed": seed,
                    "arm": arm,
                    "nll": ev["nll"],
                    "accuracy": ev["accuracy"],
                    "layer_rms": rms,
                    "seconds": round(info["seconds"], 2),
                }
                _save_json(out_path, saved)
                _log(f"V1b {key}: nll={ev['nll']:.5f} query0={rms['query0']:.4f} vocab={rms['vocab']:.4f} ({elapsed:.1f}s)")
                del net
                if torch.cuda.is_available():
                    torch.cuda.empty_cache()

    # Summarize Part A (4-seed comparisons) and Part B (combined 12-seed Direct vs Matched).
    summary = {"part_a": {}, "combined_12seed": {}}
    for lr_s in ("0.001", "0.032"):
        d4 = [v1["runs"][f"lr{lr_s}_s{s}_direct"]["nll"] for s in (0, 1, 2, 3)]
        m4 = [v1["runs"][f"lr{lr_s}_s{s}_matched"]["nll"] for s in (0, 1, 2, 3)]
        i4 = [saved["part_a"][f"lr{lr_s}_s{s}_direct_indep"]["nll"] for s in (0, 1, 2, 3)]
        o4 = [saved["part_a"][f"lr{lr_s}_s{s}_direct_numpy_ortho"]["nll"] for s in (0, 1, 2, 3)]
        summary["part_a"][lr_s] = {
            "direct_mean_s0_3": float(np.mean(d4)),
            "matched_mean_s0_3": float(np.mean(m4)),
            "indep_mean_s0_3": float(np.mean(i4)),
            "numpy_ortho_mean_s0_3": float(np.mean(o4)),
            "direct_minus_indep": _seed_t([a - b for a, b in zip(d4, i4, strict=True)]),
            "direct_minus_numpy_ortho": _seed_t([a - b for a, b in zip(d4, o4, strict=True)]),
            "matched_minus_numpy_ortho": _seed_t([a - b for a, b in zip(m4, o4, strict=True)]),
        }
        d12 = [v1["runs"][f"lr{lr_s}_s{s}_direct"]["nll"] for s in range(8)] + [
            saved["part_b"][f"lr{lr_s}_s{s}_direct"]["nll"] for s in (8, 9, 10, 11)
        ]
        m12 = [v1["runs"][f"lr{lr_s}_s{s}_matched"]["nll"] for s in range(8)] + [
            saved["part_b"][f"lr{lr_s}_s{s}_matched"]["nll"] for s in (8, 9, 10, 11)
        ]
        diffs12 = [a - b for a, b in zip(d12, m12, strict=True)]
        diffs_8_11 = diffs12[8:]
        summary["combined_12seed"][lr_s] = {
            "per_seed_diff": [{"seed": s, "direct": d12[s], "matched": m12[s], "diff": diffs12[s]} for s in range(12)],
            "fresh_4seeds_8_11": _seed_t(diffs_8_11),
            "all_12seeds": _seed_t(diffs12),
            "direct_12seed_mean": float(np.mean(d12)),
            "matched_12seed_mean": float(np.mean(m12)),
            "direct_gt_matched_count": sum(x > 0 for x in diffs12),
        }
    saved["summary"] = summary
    _save_json(out_path, saved)
    return saved


def main() -> None:
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    test_rows = torch.as_tensor(data_mod.load(DATA, "test"), device=DEVICE, dtype=torch.long)
    v1 = run_v1(test_rows)
    v2 = run_v2(test_rows)
    v3 = run_v3(v2)
    v4 = run_v4(test_rows)
    v5 = run_v5(test_rows)
    v4b = run_v4b(test_rows)
    v1b = run_v1b(test_rows, v1)

    ledger = _read_json(BUDGET_FILE, {"seconds": 0.0})
    summary = {
        "generated_utc": _now(),
        "gpu_minutes_used": round(ledger["seconds"] / 60.0, 2),
        "gpu_budget_cap_minutes": BUDGET_CAP_SECONDS / 60.0,
        "v1_direct_matched": v1["summary"],
        "v1b_paradox_resolution": v1b["summary"],
        "v2_dense_multiseed": v2["summary"],
        "v2_dense_swaps": v2["swaps"],
        "v3_fresh_test_manifest": v3["manifest"],
        "v3_fresh_test_contrasts": v3["contrasts"],
        "v4_staged_lr": v4["runs"],
        "v4b_staged_e2e": v4b,
        "v5_confounders": v5,
    }
    _save_json(AUDIT_DIR / "summary.json", summary)
    _log(f"All verification experiments V1-V5 + V4b + V1b complete in {summary['gpu_minutes_used']:.2f} GPU-minutes!")


if __name__ == "__main__":
    main()
