"""Recompute the tuning selections and contrasts without the package's analysis code.

Reads only design.json and the per-story score files (results/<id>/dev/*.npz, results/<id>/E*.npz), then compares
with results/analysis.json. Rules follow the amendments' text, not analysis.py:
reports/amendment-tuning.md (grid, selection, bootstrap, seed interval) and
reports/amendment-tuning-extension.md (rung-2 rule). Run: uv run python scripts/recompute_tuning.py
"""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
RUNS = {r["id"]: r for r in json.loads((ROOT / "design.json").read_text(encoding="utf-8"))["runs"]}
# For 2 degrees of freedom the t CDF is 1/2 + t / (2 sqrt(2 + t^2)), so the 0.975 quantile is
# a sqrt(2 / (1 - a^2)) with a = 0.95: a closed form, independent of the tabulated constant.
T975_2 = .95 * np.sqrt(2 / (1 - .95 ** 2))
BASE = {"primary": {("two", s): f"{1 + 4 * s:02}" for s in range(3)} | {("direct", s): f"{2 + 4 * s:02}" for s in range(3)}
        | {("matched", s): f"{3 + 4 * s:02}" for s in range(3)} | {("one", s): f"{4 + 4 * s:02}" for s in range(3)},
        "static": {("two", 0): "52", ("one", 0): "53"}, "dense": {("two", 0): "68", ("one", 0): "69"}}


def arm(r):
    """Arm name from the run definition (direct, matched, two or one generators)."""
    if r["mode"] == "direct":
        return "matched" if r.get("matched") else "direct"
    return "two" if r["levels"] == 2 else "one"


def dev_nll(rid):
    """Token-weighted NLL over the 512 development stories, from the run's per-story dev scores."""
    with np.load(next((RES / rid / "dev").glob("*.npz"))) as z:
        assert len(z["count"]) == 512
        return float(z["loss"].sum() / z["count"].sum())


def grid(extended):
    """(family, arm) -> rate -> seed -> run id, for the registered or the extended grid."""
    out = {}
    for fam, cells in BASE.items():
        for (a, s), rid in cells.items():
            out.setdefault((fam, a), {}).setdefault(.001, {})[s] = rid
    for rid, r in RUNS.items():
        if not r.get("tuning") or (r.get("extension") and not extended):
            continue
        if r.get("extension") and not (RES / rid / "dev").is_dir():
            continue  # rung-2 cells that the rule did not require were never trained
        out.setdefault((r["tuning"], arm(r)), {}).setdefault(r["lr"], {})[r["seed"]] = rid
    return out


def select(rates):
    """Lowest seed-mean development NLL; ties within 1e-4 go to the lower rate."""
    means = {lr: np.mean([dev_nll(rid) for rid in seeds.values()]) for lr, seeds in rates.items()}
    best = min(means.values())
    return min(lr for lr, m in means.items() if m <= best + 1e-4), means


def story(rid):
    """Per-story summed loss and token counts on the 2,048 test stories."""
    path = [p for p in (RES / rid).glob("E*.npz") if p.stem not in ("E11.0", "E23.0")][0]
    with np.load(path) as z:
        return z["loss"].astype(float), z["count"].astype(float)


def contrast(two, other):
    """Seed-averaged paired difference, 10,000-draw story bootstrap (PCG64 20261217), seed t-interval."""
    diffs, counts, per_seed = [], None, []
    for a, b in zip(two, other):
        (la, ca), (lb, cb) = story(a), story(b)
        assert np.array_equal(ca, cb)
        diffs.append(la - lb)
        counts = ca
        per_seed.append((la - lb).sum() / ca.sum())
    d = np.mean(diffs, axis=0)
    rng = np.random.default_rng(20261217)
    draws = rng.integers(len(d), size=(10_000, len(d)))
    boot = d[draws].sum(axis=1) / counts[draws].sum(axis=1)
    v = np.array(per_seed)
    half = T975_2 * v.std(ddof=1) / np.sqrt(len(v))
    return dict(delta=d.sum() / counts.sum(), low=np.quantile(boot, .025), high=np.quantile(boot, .975),
                seed_low=v.mean() - half, seed_high=v.mean() + half)


def check(extended):
    key = "tuning_extension" if extended else "tuning"
    saved = json.loads((RES / "analysis.json").read_text(encoding="utf-8"))[key]
    cells = grid(extended)
    worst = 0.
    for (fam, a), rates in sorted(cells.items()):
        lr, _ = select(rates)
        assert lr == saved["selection"][fam][a]["lr"], (fam, a, lr)
    picks = {a: select(cells[("primary", a)])[0] for a in ("two", "one", "direct", "matched")}
    two = [cells[("primary", "two")][picks["two"]][s] for s in range(3)]
    rows = {r["name"]: r for r in saved["contrasts"]}
    for name, other in (("Tuned prompt", "one"), ("Tuned prompt vs direct", "direct"), ("Tuned prompt vs matched", "matched")):
        mine = contrast(two, [cells[("primary", other)][picks[other]][s] for s in range(3)])
        row = rows[name]
        pairs = [(mine["delta"], row["delta"]), (mine["low"], row["low"]), (mine["high"], row["high"]),
                 (mine["seed_low"], row["seed_interval"]["low"]), (mine["seed_high"], row["seed_interval"]["high"])]
        worst = max(worst, *(abs(x - y) for x, y in pairs))
        print(f"  {name}: Δ {mine['delta']:+.5f} [{mine['low']:+.5f}, {mine['high']:+.5f}] "
              f"seed [{mine['seed_low']:+.4f}, {mine['seed_high']:+.4f}]")
    print(f"{key}: selections match; largest difference from analysis.json {worst:.2e}")
    return worst


if __name__ == "__main__":
    print(f"t(0.975, 2) from the closed form: {T975_2:.12f}")
    assert max(check(False), check(True)) < 1e-9
