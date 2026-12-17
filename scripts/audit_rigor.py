"""Independent offline scientific audit of HyperHyperLLM.

Global context:
    Recomputes every primary, secondary, intervention, preservation, crossover,
    tuning, and grid-extension statistic directly from raw score archives (.npz)
    and JSON records without importing ``hyperhyperllm.analysis`` or
    ``hyperhyperllm.crossover``. Also verifies checkpoint SHA-256 integrity,
    git registration chronology, data-leakage sensitivity, algebraic Gaussian
    invariance of matched direct initialization, Stage 3 projection error
    amplification, and finite-difference gradient flow through both generators.

Local output:
    Writes a machine-readable audit artifact to ``results/audit/offline_audit.json``
    and logs progress with UTC timestamps.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import torch
from dotenv import load_dotenv
from safetensors.torch import load_file
from tokenizers import Tokenizer

from hyperhyperllm import data as data_mod
from hyperhyperllm.model import (
    Chain,
    _decoder_stats,
    decode,
    decoder_layout,
    decoder_sizes,
)

# Repository and private state roots (mirrors study.py without importing analysis/crossover).
ROOT = Path.cwd()
load_dotenv(ROOT / ".env")
HOME = Path(os.getenv("HH_HOME", str(ROOT / ".private"))).resolve()
DATA = HOME / "data"
RESULTS = (ROOT / os.getenv("HH_RESULTS", "results")).resolve()
AUDIT_DIR = RESULTS / "audit"

# Preregistered paired bootstrap parameters (reports/preregistration.md).
BOOTSTRAP_SEED = 20261217
BOOTSTRAP_DRAWS = 10_000
# Exact closed-form two-sided 95% Student-t quantile for df = 2:
# CDF(t; df=2) = 1/2 + t / (2 sqrt(2 + t^2)) => t / sqrt(2 + t^2) = 0.95.
# Ref: NIST/SEMATECH e-Handbook Table 1.3.6.7.2.
T975_DF2 = 0.95 * math.sqrt(2.0 / (1.0 - 0.95**2))


def _now() -> str:
    """Return an ISO-8601 UTC timestamp for audit logs and artifacts."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _sha256(path: Path) -> str:
    """Stream-hash a file with SHA-256 without loading large blobs into RAM."""
    with path.open("rb") as fh:
        return hashlib.file_digest(fh, "sha256").hexdigest()


def _read_json(path: Path) -> dict | list | None:
    """Load UTF-8 JSON if present, returning None otherwise."""
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def _paired_bootstrap(
    diff: np.ndarray,
    count: np.ndarray,
    *,
    relative: bool = False,
    seed: int = BOOTSTRAP_SEED,
    draws: int = BOOTSTRAP_DRAWS,
) -> dict[str, float]:
    """Independent paired story/pair ratio bootstrap (Koehn 2004; preregistration.md).

    Resamples story (or disjoint pair) indices with replacement using NumPy PCG64,
    recomputing the token-weighted ratio sum(diff) / sum(count) on each draw.
    """
    diff = np.asarray(diff, dtype=np.float64)
    count = np.asarray(count, dtype=np.float64)
    assert diff.ndim == 1 and diff.shape == count.shape and len(count) > 0
    assert np.isfinite(diff).all() and np.isfinite(count).all() and np.all(count > 0)

    def _stat(num: np.ndarray | float, den: np.ndarray | float) -> np.ndarray | float:
        r = num / den
        return np.expm1(r) if relative else r

    # Match chunked PCG64 draw order (100 batches of 100) for exact reproducibility audit,
    # and also compare against a single vectorized draw with an independent seed below.
    rng = np.random.default_rng(seed)
    samples = []
    for _ in range(draws // 100):
        idx = rng.integers(len(diff), size=(100, len(diff)))
        samples.append(_stat(diff[idx].sum(axis=1), count[idx].sum(axis=1)))
    arr = np.concatenate(samples)
    lo, hi = np.quantile(arr, [0.025, 0.975])
    return {
        "delta": float(_stat(diff.sum(), count.sum())),
        "low": float(lo),
        "high": float(hi),
    }


def _seed_t_interval(values: list[float]) -> dict[str, float]:
    """Compute paired two-sided 95% Student-t interval across three matched seeds."""
    v = np.asarray(values, dtype=np.float64)
    assert len(v) == 3 and np.isfinite(v).all()
    mean = float(v.mean())
    sd = float(v.std(ddof=1))
    half = float(T975_DF2 * sd / math.sqrt(len(v)))
    return {"mean": mean, "sd": sd, "low": mean - half, "high": mean + half, "df": 2}


def _average_ranks(values: np.ndarray) -> np.ndarray:
    """Compute exact 1-based midranks (average ranks on ties) for Spearman correlation.

    Ref: SciPy ``scipy.stats.rankdata(..., method='average')`` definition.
    """
    arr = np.asarray(values, dtype=np.float64)
    order = np.argsort(arr, kind="mergesort")
    sorted_arr = arr[order]
    ranks = np.empty(len(arr), dtype=np.float64)
    i = 0
    while i < len(arr):
        j = i + 1
        while j < len(arr) and sorted_arr[j] == sorted_arr[i]:
            j += 1
        avg_rank = 0.5 * (i + j - 1) + 1.0
        ranks[order[i:j]] = avg_rank
        i = j
    return ranks


def _spearman_exact(x: list[float], y: list[float]) -> float:
    """Compute tie-aware Spearman rank correlation via Pearson correlation of midranks."""
    rx = _average_ranks(np.asarray(x, dtype=np.float64))
    ry = _average_ranks(np.asarray(y, dtype=np.float64))
    return float(np.corrcoef(rx, ry)[0, 1])


def _load_npz_pair(path_a: Path, path_b: Path, *, swap: bool = False) -> tuple[np.ndarray, np.ndarray]:
    """Load aligned per-story loss sums and valid token counts directly from .npz files."""
    with np.load(path_a) as fa, np.load(path_b) as fb:
        token_swap = path_a.name == "E18.0.npz"
        count = fa["count"].astype(np.float64)
        expected = fb["count"].astype(np.float64)
        if token_swap:
            expected = np.repeat(expected.reshape(-1, 2).min(axis=1), 2)
        assert np.array_equal(count, expected), f"Count mismatch: {path_a} vs {path_b}"
        ref = fa["reference_loss"].astype(np.float64) if token_swap else fb["loss"].astype(np.float64)
        diff = fa["loss"].astype(np.float64) - ref
        if swap:
            return diff.reshape(-1, 2).sum(axis=1), count.reshape(-1, 2).sum(axis=1)
        return diff, count


def _primary_label(run: dict) -> str:
    """Derive each run's primary held-out endpoint label purely from its config fields."""
    if run.get("large"):
        return "scale"
    if run["mode"] == "direct":
        return "E02.0"
    if run["mode"] == "static":
        return "E03.0"
    if run["mode"] == "staged":
        return "E05.0" if run["levels"] == 1 else "E06.0"
    if run.get("generator") == "dense":
        return "E21.0" if run["levels"] == 2 else "E22.0"
    if run["mode"] == "prompt":
        return "E09.0"
    if run["mode"] == "token":
        return "E16.0" if run["levels"] == 2 else "E14.0"
    raise ValueError(f"Unknown run config: {run}")


def audit_integrity_and_chronology(design: dict) -> dict:
    """Verify SHA-256 digests of all public scores, local checkpoints, and git registration order."""
    runs = {r["id"]: r for r in design["runs"]}
    data_man = _read_json(RESULTS / "data.json")
    local_man = _read_json(DATA / "manifest.json")
    manifest_match = data_man == local_man
    manifest_hash = hashlib.sha256(
        json.dumps(data_man, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()

    errors: list[str] = []
    evaluated_count = 0
    local_ckpt_checked = 0
    dev_checked = 0
    no_improvement_train_vs_analysis: list[dict] = []

    for rid, r in runs.items():
        ev = _read_json(RESULTS / rid / "eval.json")
        tr = _read_json(RESULTS / rid / "train.json")
        if ev is None:
            continue
        evaluated_count += 1
        if tr is None:
            errors.append(f"{rid}: eval.json exists without train.json")
            continue
        # Verify training manifest and config identity.
        if tr["manifest"] != manifest_hash or tr["config"] != r:
            errors.append(f"{rid}: train.json manifest/config mismatch")
        # Verify evaluation lineage.
        expected_lineage = {
            "manifest": tr["manifest"],
            "model": tr["sha256"],
            "windows": data_man["splits"]["test"]["sha256"],
            "stories": data_man["splits"]["test"]["story_ids_sha256"],
            "tokenizer": data_man["tokenizer"]["sha256"],
        }
        if ev["lineage"] != expected_lineage:
            errors.append(f"{rid}: eval.json lineage mismatch")
        # Verify every .npz file hash and exact NLL/accuracy match.
        for fn, expected_sha in ev["scores"].items():
            p = RESULTS / rid / fn
            if not p.is_file() or _sha256(p) != expected_sha:
                errors.append(f"{rid}/{fn}: missing or SHA-256 mismatch")
                continue
            ep_key = fn.removesuffix(".npz").replace("-", ":")
            with np.load(p) as z:
                n = int(z["count"].sum())
                nll = float(z["loss"].sum() / n)
                acc = float(z["correct"].sum() / n)
            ep = ev["endpoints"][ep_key]
            if abs(nll - ep["nll"]) > 1e-12 or abs(acc - ep["accuracy"]) > 1e-12 or n != ep["tokens"]:
                errors.append(f"{rid}/{fn}: recomputed metric differs from eval.json")
        # Verify local safetensors checkpoints on disk.
        ckpt_dir = HOME / "checkpoints" / rid
        model_file = ckpt_dir / "model.safetensors"
        step0_file = ckpt_dir / "step-0.safetensors"
        if model_file.is_file():
            local_ckpt_checked += 1
            if _sha256(model_file) != tr["sha256"]:
                errors.append(f"{rid}: local model.safetensors SHA-256 mismatch")
            if step0_file.is_file() and _sha256(step0_file) != tr["checkpoints"]["0"]:
                errors.append(f"{rid}: local step-0.safetensors SHA-256 mismatch")
        # Verify dev.json if present.
        dv = _read_json(RESULTS / rid / "dev.json")
        if dv is not None:
            dev_checked += 1
            if dv["model"] != tr["sha256"] or dv["windows"] != data_man["splits"]["dev"]["sha256"]:
                errors.append(f"{rid}/dev.json: model/window digest mismatch")
            for fn, expected_sha in dv["scores"].items():
                p = RESULTS / rid / "dev" / fn
                if not p.is_file() or _sha256(p) != expected_sha:
                    errors.append(f"{rid}/dev/{fn}: missing or SHA-256 mismatch")
        # Check train.py vs analysis.py no-improvement clause on every non-staged run.
        if r["mode"] != "staged":
            dev_curve = [h["dev_loss"] for h in tr["history"] if "dev_loss" in h]
            if len(dev_curve) > 1:
                train_fail = dev_curve[-1] >= dev_curve[0]
                analysis_fail = min(dev_curve[1:]) >= dev_curve[0]
                if train_fail or analysis_fail:
                    no_improvement_train_vs_analysis.append(
                        {"id": rid, "train_fail": train_fail, "analysis_fail": analysis_fail}
                    )

    # Verify git registration commit timestamps strictly precede run starts.
    reg_files = [
        ("original", "reports/preregistration.md", [f"{i:02d}" for i in range(1, 74)] + ["L01"]),
        ("init_amendment", "reports/amendment-initialization.md", [f"{i:02d}" for i in range(74, 82)]),
        ("tuning_amendment", "reports/amendment-tuning.md", [str(i) for i in range(82, 147)]),
        ("extension_amendment", "reports/amendment-tuning-extension.md", [str(i) for i in range(147, 171)]),
    ]
    chronology = {}
    for label, rel_path, ids in reg_files:
        # Earliest commit adding the protocol document (ISO-8601 strict UTC).
        out = subprocess.check_output(
            ["git", "log", "--diff-filter=A", "--format=%H %cI", "--", rel_path],
            text=True,
            encoding="utf-8",
        ).strip()
        commit, ts_raw = out.splitlines()[-1].split()
        cutoff = datetime.fromisoformat(ts_raw).astimezone(timezone.utc)
        starts = []
        for rid in ids:
            tr = _read_json(RESULTS / rid / "train.json")
            if tr is not None:
                starts.append((datetime.fromisoformat(tr["started"]).astimezone(timezone.utc), rid))
        starts.sort()
        violations = [rid for dt, rid in starts if dt < cutoff]
        chronology[label] = {
            "commit": commit,
            "registered_utc": cutoff.isoformat(timespec="seconds"),
            "earliest_run": starts[0][1] if starts else None,
            "earliest_start_utc": starts[0][0].isoformat(timespec="seconds") if starts else None,
            "latest_run": starts[-1][1] if starts else None,
            "latest_start_utc": starts[-1][0].isoformat(timespec="seconds") if starts else None,
            "violations": violations,
        }

    return {
        "manifest_matches_local": manifest_match,
        "evaluated_runs": evaluated_count,
        "local_checkpoints_verified": local_ckpt_checked,
        "dev_records_verified": dev_checked,
        "integrity_errors": errors,
        "no_improvement_triggers": no_improvement_train_vs_analysis,
        "chronology": chronology,
    }


def audit_statistics(design: dict) -> dict:
    """Independently recompute all registered, crossover, tuning, and extension statistics."""
    runs = {r["id"]: r for r in design["runs"]}
    published = _read_json(RESULTS / "analysis.json")
    discrepancies: list[str] = []

    def _ep_path(rid: str, label: str | None = None) -> Path:
        lbl = label or _primary_label(runs[rid])
        return RESULTS / rid / (lbl.replace(":", "-") + ".npz")

    # 1. Registered 7 contrasts.
    pairs_spec = {
        "Prompt": [(1, 4), (5, 8), (9, 12)],
        "Static": [(52, 53), (54, 55), (56, 57)],
        "Token": [(60, 61), (62, 63), (64, 65)],
        "Dense": [(68, 69), (70, 71), (72, 73)],
        "Prompt vs direct": [(1, 2), (5, 6), (9, 10)],
        "Prompt vs matched": [(1, 3), (5, 7), (9, 11)],
    }
    pub_comp = {c["name"]: c for c in published["comparisons"]}
    recomputed_comp = {}
    collected_diffs = {}
    for title, id_pairs in pairs_spec.items():
        seed_pairs = [
            _load_npz_pair(_ep_path(f"{a:02d}"), _ep_path(f"{b:02d}")) for a, b in id_pairs
        ]
        counts = seed_pairs[0][1]
        assert all(np.array_equal(c, counts) for _, c in seed_pairs)
        mean_diff = np.mean([d for d, _ in seed_pairs], axis=0)
        boot = _paired_bootstrap(mean_diff, counts)
        seed_vals = [float(d.sum() / c.sum()) for d, c in seed_pairs]
        t_ci = _seed_t_interval(seed_vals)
        # Also verify bootstrap invariance to fresh seed (seed=99999, 20k draws).
        alt_boot = _paired_bootstrap(mean_diff, counts, seed=99999, draws=20_000)
        # Outlier influence check: drop top 1% stories by |mean_diff| (20 stories).
        keep = np.argsort(np.abs(mean_diff))[: len(mean_diff) - 20]
        trimmed_delta = float(mean_diff[keep].sum() / counts[keep].sum())
        recomputed_comp[title] = {
            **boot,
            "values": seed_vals,
            "seed_interval": t_ci,
            "alt_seed_20k_ci": [alt_boot["low"], alt_boot["high"]],
            "trimmed_1pct_delta": trimmed_delta,
        }
        collected_diffs[title] = (seed_pairs, counts)
        # Compare against published analysis.json.
        pub = pub_comp[title]
        for k in ("delta", "low", "high"):
            if abs(boot[k] - pub[k]) > 1e-12:
                discrepancies.append(f"comparison {title}.{k}: {boot[k]} vs {pub[k]}")
        for k in ("mean", "sd", "low", "high"):
            if abs(t_ci[k] - pub["seed_interval"][k]) > 1e-12:
                discrepancies.append(f"comparison {title}.seed_interval.{k}: {t_ci[k]} vs {pub['seed_interval'][k]}")

    # Mean across schedules (Prompt, Static, Token).
    joint_pairs = []
    counts = collected_diffs["Prompt"][1]
    for s in range(3):
        d = np.mean([collected_diffs[k][0][s][0] for k in ("Prompt", "Static", "Token")], axis=0)
        joint_pairs.append((d, counts))
    mean_joint = np.mean([d for d, _ in joint_pairs], axis=0)
    joint_boot = _paired_bootstrap(mean_joint, counts)
    joint_vals = [float(d.sum() / c.sum()) for d, c in joint_pairs]
    joint_t = _seed_t_interval(joint_vals)
    recomputed_comp["Mean across schedules"] = {**joint_boot, "values": joint_vals, "seed_interval": joint_t}
    for k in ("delta", "low", "high"):
        if abs(joint_boot[k] - pub_comp["Mean across schedules"][k]) > 1e-12:
            discrepancies.append(f"Mean across schedules.{k} mismatch")

    # 2. Preservation test (run 18 vs 02, 06, 10).
    recomputed_pres = {}
    for idx, src in enumerate(("02", "06", "10")):
        d, c = _load_npz_pair(_ep_path("18", f"E06.{idx}"), _ep_path(src))
        st = _paired_bootstrap(d, c, relative=True)
        recomputed_pres[src] = st
        for k in ("delta", "low", "high"):
            if abs(st[k] - published["preservation"][src][k]) > 1e-12:
                discrepancies.append(f"preservation {src}.{k} mismatch")

    # 3. Registered interventions (all 30).
    for key, pub_val in published["interventions"].items():
        rid, label = key.split("-")
        is_swap = label[:3] in ("E11", "E18", "E23")
        d, c = _load_npz_pair(_ep_path(rid, label), _ep_path(rid), swap=is_swap)
        st = _paired_bootstrap(d, c)
        raised = int((d > 0).sum())
        if abs(st["delta"] - pub_val["delta"]) > 1e-12 or abs(st["low"] - pub_val["low"]) > 1e-12 or raised != pub_val["raised"]:
            discrepancies.append(f"intervention {key} mismatch")

    # 4. Crossover inner & outer grids.
    with np.load(_ep_path("02")) as z0:
        base_count = z0["count"].astype(np.float64)
    inner_ids = (("15", "16", "17"), ("74", "75", "76"), ("77", "78", "79"))
    outer_ids = ("18", "80", "81")
    for kind, loss_grid in (
        ("inner", [[np.load(_ep_path(rid, "E05.0"))["loss"].astype(np.float64) for rid in row] for row in inner_ids]),
        ("outer", [[np.load(_ep_path(rid, f"E06.{j}"))["loss"].astype(np.float64) for j in range(3)] for rid in outer_ids]),
    ):
        arr = np.asarray(loss_grid)
        margins = np.stack([arr[i, i] - np.delete(arr[:, i], i, axis=0).mean(axis=0) for i in range(3)])
        overall = _paired_bootstrap(margins.mean(axis=0), base_count)
        for k in ("delta", "low", "high"):
            if abs(overall[k] - published["assignments"][kind][k]) > 1e-12:
                discrepancies.append(f"crossover {kind}.{k} mismatch")

    # 5. Tuning & Extension independent verification + exact Spearman tie check + E23 swap table.
    tuning_pub = published["tuning"]
    ext_pub = published["tuning_extension"]
    primary_done = [c for c in tuning_pub["cells"] if c["family"] == "primary" and c["test"] is not None]
    devs = [c["dev"] for c in primary_done]
    tests = [c["test"] for c in primary_done]
    exact_rho = _spearman_exact(devs, tests)
    pub_rho = tuning_pub["agreement"]["spearman"]
    dev_ties = len(devs) - len(set(devs))
    test_ties = len(tests) - len(set(tests))

    # Recompute exact dev margin for Direct 0.016 vs 0.032 in extension.
    ext_direct_means = ext_pub["selection"]["primary"]["direct"]["means"]
    direct_016_vs_032_dev_margin = float(ext_direct_means["0.016"] - ext_direct_means["0.032"])
    # Check per-seed Direct 0.016 vs 0.032 on dev and test!
    direct_016_032_seeds = []
    for s in (0, 1, 2):
        c16 = next(c for c in ext_pub["cells"] if (c["family"], c["arm"], c["seed"], c["lr"]) == ("primary", "direct", s, 0.016))
        c32 = next(c for c in ext_pub["cells"] if (c["family"], c["arm"], c["seed"], c["lr"]) == ("primary", "direct", s, 0.032))
        direct_016_032_seeds.append({
            "seed": s,
            "dev_016": c16["dev"],
            "dev_032": c32["dev"],
            "dev_diff_032_minus_016": c32["dev"] - c16["dev"],
            "test_016": c16["test"],
            "test_032": c32["test"],
            "test_diff_032_minus_016": c32["test"] - c16["test"],
        })

    # Recompute E23 dense swaps across all rates directly from .npz files.
    dense_swaps_by_lr = {}
    for rid, r in runs.items():
        if r.get("generator") == "dense" and r["levels"] == 2 and r["seed"] == 0:
            p_swap = RESULTS / rid / "E23.0.npz"
            p_base = RESULTS / rid / "E21.0.npz"
            if p_swap.is_file() and p_base.is_file():
                d, c = _load_npz_pair(p_swap, p_base, swap=True)
                st = _paired_bootstrap(d, c)
                dense_swaps_by_lr[str(r["lr"])] = {
                    "id": rid,
                    **st,
                    "raised": int((d > 0).sum()),
                    "units": int(len(d)),
                }

    return {
        "discrepancies": discrepancies,
        "registered_comparisons": recomputed_comp,
        "preservation": recomputed_pres,
        "spearman_exact": exact_rho,
        "spearman_published": pub_rho,
        "spearman_diff": abs(exact_rho - pub_rho),
        "tuning_primary_ties": {"dev": dev_ties, "test": test_ties},
        "direct_016_vs_032_dev_margin": direct_016_vs_032_dev_margin,
        "direct_016_vs_032_by_seed": direct_016_032_seeds,
        "dense_e23_swaps_seed0_by_lr": dense_swaps_by_lr,
    }


def audit_leakage_sensitivity() -> dict:
    """Audit train-test overlaps and test whether excluding overlapping test stories changes any verdict."""
    tr = data_mod.load(DATA, "train", seed=0)
    dv = data_mod.load(DATA, "dev")
    te = data_mod.load(DATA, "test")

    # 1. Exact decoded-window Jaccard >= 0.8 verification using Xiao et al. prefix filter.
    tok = Tokenizer.from_file(str(DATA / "tokenizer.json"))
    te_txt = tok.decode_batch(te.tolist())
    tr_txt = tok.decode_batch(tr.tolist())
    dv_txt = tok.decode_batch(dv.tolist())

    near_test = data_mod._Near()
    for s in te_txt:
        near_test.add(data_mod._shingles(s))
    train_vs_test_j80 = sum(1 for s in tr_txt if near_test.contains(data_mod._shingles(s)))
    dev_vs_test_j80 = sum(1 for s in dv_txt if near_test.contains(data_mod._shingles(s)))

    # 2. Identify test stories with exact 32-token prompt match OR exact 16-token continuation span match in train.
    tr_prompts = set(map(bytes, tr[:, :32]))
    prompt_overlap_mask = np.array([row[:32].tobytes() in tr_prompts for row in te], dtype=bool)

    te_16: dict[bytes, set[int]] = {}
    for idx, row in enumerate(te):
        valid = row[row != data_mod.PAD]
        for i in range(32, len(valid) - 15):
            te_16.setdefault(valid[i : i + 16].tobytes(), set()).add(idx)
    span16_indices: set[int] = set()
    span16_hits = 0
    for row in tr:
        valid = row[row != data_mod.PAD]
        for i in range(0, len(valid) - 15):
            key = valid[i : i + 16].tobytes()
            if key in te_16:
                span16_hits += 1
                span16_indices.update(te_16[key])
    span16_mask = np.zeros(len(te), dtype=bool)
    if span16_indices:
        span16_mask[list(span16_indices)] = True
    clean_mask = ~(prompt_overlap_mask | span16_mask)

    # 3. Recompute key contrasts on ALL 2,048 vs CLEAN (no 32-tok prompt or 16-tok span overlap) stories.
    def _subset_contrast(id_pairs: list[tuple[str, str]], mask: np.ndarray) -> dict[str, float]:
        diffs, counts = [], None
        for a, b in id_pairs:
            # Determine primary .npz filename directly from eval.json endpoints.
            def _p(rid: str) -> Path:
                ev = _read_json(RESULTS / rid / "eval.json")
                primary_fn = next(
                    ep["scores"]
                    for k, ep in ev["endpoints"].items()
                    if k[:3] in ("E02", "E03", "E09", "E14", "E16", "E21", "E22")
                )
                return RESULTS / rid / primary_fn

            d, c = _load_npz_pair(_p(a), _p(b))
            diffs.append(d[mask])
            counts = c[mask]
        return _paired_bootstrap(np.mean(diffs, axis=0), counts)

    all_mask = np.ones(len(te), dtype=bool)
    sensitivity = {}
    for name, pairs in [
        ("Registered Prompt (2 vs 1)", [("01", "04"), ("05", "08"), ("09", "12")]),
        ("Registered Prompt vs Direct", [("01", "02"), ("05", "06"), ("09", "10")]),
        ("Tuned Prompt (0.008 vs 0.016)", [("106", "119"), ("110", "123"), ("114", "127")]),
        ("Tuned Prompt vs Direct (0.016)", [("106", "120"), ("110", "124"), ("114", "128")]),
        ("Extended Prompt vs Direct (0.032)", [("106", "148"), ("110", "151"), ("114", "154")]),
    ]:
        sensitivity[name] = {
            "all_2048": _subset_contrast(pairs, all_mask),
            "clean_subset": _subset_contrast(pairs, clean_mask),
            "overlap_only": _subset_contrast(pairs, ~clean_mask),
        }

    return {
        "train_vs_test_jaccard_ge_08": train_vs_test_j80,
        "dev_vs_test_jaccard_ge_08": dev_vs_test_j80,
        "test_stories_exact_32tok_prompt_in_train": int(prompt_overlap_mask.sum()),
        "test_stories_exact_16tok_cont_in_train": int(span16_mask.sum()),
        "span16_total_occurrences": span16_hits,
        "clean_test_stories": int(clean_mask.sum()),
        "overlap_test_stories": int((~clean_mask).sum()),
        "contrast_sensitivity": sensitivity,
    }


def audit_math_and_antihack() -> dict:
    """Verify Direct vs Matched Gaussian invariance, gradients, suffix non-leakage, and Stage 3 amplification."""
    # 1. Exact orthogonal invariance check on Direct vs Direct-matched (seeds 0, 1, 2).
    center, scale = _decoder_stats(False)
    ortho_checks = []
    for seed, d_id, m_id in [(0, "02", "03"), (1, "06", "07"), (2, "10", "11")]:
        wd = load_file(str(HOME / "checkpoints" / d_id / "step-0.safetensors"))["direct"]
        wm = load_file(str(HOME / "checkpoints" / m_id / "step-0.safetensors"))["direct"]
        zd = ((wd - center) / scale).view(-1, 32)
        zm = ((wm - center) / scale).view(-1, 32)
        mat = torch.linalg.lstsq(zd, zm).solution
        lin_err = float((zd @ mat - zm).abs().max())
        orth_err = float((mat @ mat.T - torch.eye(32)).abs().max())
        det = float(torch.linalg.det(mat))
        # Check fourth moment (kurtosis) and chunk-norm preservation.
        kurt_d = float(((zd - zd.mean()) ** 4).mean() / zd.var() ** 2)
        kurt_m = float(((zm - zm.mean()) ** 4).mean() / zm.var() ** 2)
        chunk_norm_err = float((zd.norm(dim=1) - zm.norm(dim=1)).abs().max())
        ortho_checks.append({
            "seed": seed,
            "ids": [d_id, m_id],
            "blockwise_linear_max_err": lin_err,
            "matrix_orthogonality_max_err": orth_err,
            "matrix_det": det,
            "chunk_norm_max_err": chunk_norm_err,
            "kurtosis_direct": kurt_d,
            "kurtosis_matched": kurt_m,
        })

    # 2. Independent FP64 finite-difference gradient check across EVERY parameter tensor of two-stage chains.
    grad_checks = {}
    tokens = torch.tensor([[1, 7, 19, 42, 13]])
    for gen in ("chunked", "dense"):
        model = Chain(mode="prompt", levels=2, generator=gen, seed=42).double()
        with torch.no_grad():
            if gen == "chunked":
                # Move condition projection off exact zero so embed/GRU gradients are also nonzero!
                model.condition.weight.normal_(std=0.05)
        w2, w3 = model.generate_weights(tokens[:, :3])
        assert not w2.is_leaf and not w3.is_leaf
        loss = -decode(tokens[:, :-1], w3, last=True).log_softmax(-1)[0, 17]
        params = list(model.named_parameters())
        grads = torch.autograd.grad(loss, [p for _, p in params])
        per_param = {}
        eps = 1e-6
        with torch.no_grad():
            for (pname, p), g in zip(params, grads, strict=True):
                idx = int(g.abs().argmax())
                analytic = float(g.flatten()[idx])
                orig = float(p.flatten()[idx])
                p.flatten()[idx] = orig + eps
                lp = float(-model(tokens[:, :-1], condition=tokens[:, :3], last=True).log_softmax(-1)[0, 17])
                p.flatten()[idx] = orig - eps
                lm = float(-model(tokens[:, :-1], condition=tokens[:, :3], last=True).log_softmax(-1)[0, 17])
                p.flatten()[idx] = orig
                numeric = (lp - lm) / (2 * eps)
                rel_err = abs(analytic - numeric) / max(abs(analytic), 1e-12)
                per_param[pname] = {"analytic": analytic, "numeric": numeric, "rel_err": rel_err}
        grad_checks[gen] = per_param

    # 3. Suffix-mutation zero-leakage test (prompt & token modes, non-zero condition).
    leak_checks = {}
    for mode in ("prompt", "token"):
        model = Chain(mode=mode, levels=2, seed=7)
        with torch.no_grad():
            model.condition.weight.normal_(std=0.05)
        seq_a = torch.randint(3, 500, (2, 40))
        seq_b = seq_a.clone()
        seq_b[:, 35:] = torch.randint(500, 1000, (2, 5))
        with torch.no_grad():
            out_a = model(seq_a)
            out_b = model(seq_b)
            # Positions 0..34 depend only on tokens 0..34; position 34 predicts token 35!
            max_diff = float((out_a[:, :35] - out_b[:, :35]).abs().max())
        leak_checks[mode] = {"prefix_max_abs_diff_under_suffix_mutation": max_diff}

    # 4. Stage 3 projection error amplification analysis (18, 39, 40, 41, 49, 50, 51).
    stage3_amp = []
    for rid in ("18", "39", "40", "41", "49", "50", "51"):
        ev = _read_json(RESULTS / rid / "eval.json")
        for k, ep in ev["endpoints"].items():
            if not k.startswith("E06."):
                continue
            tgt_nmse = ep["target_error"]["normalized_mse"]
            dec_nmse = ep["decoder_error"]["normalized_mse"]
            stage3_amp.append({
                "run": rid,
                "endpoint": k,
                "original_id": ep["original_id"],
                "nll": ep["nll"],
                "target_hn_nmse": tgt_nmse,
                "decoder_nmse": dec_nmse,
                "amplification_ratio": dec_nmse / max(tgt_nmse, 1e-12),
                "hn_tensor_mse_codes_first_second": ep["target_error"]["tensor_mse"],
            })

    # 5. Summary of preregistered metrics previously omitted from paper.pdf.
    latency_summary = {}
    for rid in ("01", "02", "03", "04", "15", "18", "52", "53", "60", "61", "68", "69"):
        ev = _read_json(RESULTS / rid / "eval.json")
        for k, ep in ev["endpoints"].items():
            if k.startswith(("E20.", "E24.")):
                latency_summary[f"{rid}-{k}"] = {
                    "mat_median_ms": ep["median"][0] * 1000.0,
                    "mat_p95_ms": ep["p95"][0] * 1000.0,
                    "dec_median_ms": ep["median"][1] * 1000.0,
                    "dec_p95_ms": ep["p95"][1] * 1000.0,
                    "tokens_per_second": ep["tokens_per_second"],
                }

    gen_diagnostics = {}
    for rid in ("01", "02", "03", "04", "15", "18", "52", "60", "68", "69", "L01", "106", "119", "120", "148", "157", "158"):
        ev = _read_json(RESULTS / rid / "eval.json")
        exs = ev["examples"]
        reps = [e["repeated_trigram_fraction"] for e in exs if e.get("repeated_trigram_fraction") is not None]
        ovs = [e["train_8gram_fraction"] for e in exs if e.get("train_8gram_fraction") is not None]
        gen_diagnostics[rid] = {
            "eos_rate": ev["eos_rate"],
            "mean_repeated_trigram": float(np.mean(reps)) if reps else None,
            "mean_train_8gram_overlap": float(np.mean(ovs)) if ovs else None,
            "n_examples": len(exs),
        }

    # Check AdamW weight decay effect on Direct 1D RMSNorm gains at step 2048.
    norm_gain_drift = {}
    sizes = decoder_sizes(False)
    layout = decoder_layout(False)
    for rid in ("02", "03", "120", "121", "148", "149"):
        w0 = load_file(str(HOME / "checkpoints" / rid / "step-0.safetensors"))["direct"]
        wf = load_file(str(HOME / "checkpoints" / rid / "model.safetensors"))["direct"]
        off = 0
        gains0, gainsf = [], []
        for pname, shape in layout.items():
            sz = math.prod(shape)
            if len(shape) == 1:
                gains0.append(w0[off : off + sz])
                gainsf.append(wf[off : off + sz])
            off += sz
        g0, gf = torch.cat(gains0), torch.cat(gainsf)
        norm_gain_drift[rid] = {
            "step0_mean": float(g0.mean()),
            "final_mean": float(gf.mean()),
            "final_std": float(gf.std()),
            "final_min": float(gf.min()),
            "final_max": float(gf.max()),
        }

    return {
        "direct_vs_matched_orthogonal_invariance": ortho_checks,
        "fp64_finite_difference_gradients": grad_checks,
        "suffix_mutation_non_leakage": leak_checks,
        "stage3_error_amplification": stage3_amp,
        "latency_summary": latency_summary,
        "generation_diagnostics": gen_diagnostics,
        "direct_norm_gain_drift": norm_gain_drift,
    }


def audit_urls() -> dict:
    """Extract all external URLs across code, reports, paper, and docs for citation audit."""
    targets = [
        "src/hyperhyperllm/paper.py",
        "src/hyperhyperllm/model.py",
        "src/hyperhyperllm/data.py",
        "src/hyperhyperllm/analysis.py",
        "templates/README.md.in",
        "docs/guide.md",
        "docs/index.html",
        "reports/preregistration.md",
        "reports/plan.md",
        "reports/literature-review.md",
        "reports/state-of-the-art-review.md",
        "reports/standardized-methods-review.md",
        "reports/amendment-initialization.md",
        "reports/amendment-tuning.md",
        "reports/amendment-tuning-extension.md",
    ]
    all_urls: set[str] = set()
    by_file: dict[str, list[str]] = {}
    for rel in targets:
        txt = (ROOT / rel).read_text(encoding="utf-8")
        urls = sorted({u.rstrip(".,;)") for u in re.findall(r"https?://[^\s\)\"'>`]+", txt)})
        by_file[rel] = urls
        all_urls.update(urls)
    return {"total_unique_urls": len(all_urls), "urls": sorted(all_urls), "by_file_count": {k: len(v) for k, v in by_file.items()}}


def main() -> None:
    """Execute the complete independent offline audit and write results/audit/offline_audit.json."""
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    design = _read_json(ROOT / "design.json")
    print(f"[{_now()}] Running independent offline audit...", flush=True)
    integrity = audit_integrity_and_chronology(design)
    print(
        f"[{_now()}] Integrity: {integrity['evaluated_runs']} runs, "
        f"{integrity['local_checkpoints_verified']} local ckpts, "
        f"{len(integrity['integrity_errors'])} errors.",
        flush=True,
    )
    stats = audit_statistics(design)
    print(
        f"[{_now()}] Stats recomputation: {len(stats['discrepancies'])} discrepancies; "
        f"Spearman exact={stats['spearman_exact']:.6f} vs pub={stats['spearman_published']:.6f}; "
        f"Direct 0.016 vs 0.032 dev margin={stats['direct_016_vs_032_dev_margin']:+.6f}.",
        flush=True,
    )
    leakage = audit_leakage_sensitivity()
    print(
        f"[{_now()}] Leakage: J>=0.8 train-test={leakage['train_vs_test_jaccard_ge_08']}, "
        f"prompt-overlaps={leakage['test_stories_exact_32tok_prompt_in_train']}, "
        f"16-gram-overlaps={leakage['test_stories_exact_16tok_cont_in_train']}, "
        f"clean={leakage['clean_test_stories']}/2048.",
        flush=True,
    )
    math_check = audit_math_and_antihack()
    print(
        f"[{_now()}] Math/anti-hack: max ortho err="
        f"{max(x['matrix_orthogonality_max_err'] for x in math_check['direct_vs_matched_orthogonal_invariance']):.2e}, "
        f"max grad rel err="
        f"{max(v['rel_err'] for g in math_check['fp64_finite_difference_gradients'].values() for v in g.values()):.2e}, "
        f"max suffix leak="
        f"{max(v['prefix_max_abs_diff_under_suffix_mutation'] for v in math_check['suffix_mutation_non_leakage'].values()):.2e}.",
        flush=True,
    )
    urls = audit_urls()
    payload = {
        "generated_utc": _now(),
        "integrity": integrity,
        "statistics": stats,
        "leakage_sensitivity": leakage,
        "math_and_antihack": math_check,
        "urls": urls,
    }
    out_path = AUDIT_DIR / "offline_audit.json"
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"[{_now()}] Saved offline audit to {out_path}", flush=True)


if __name__ == "__main__":
    main()
