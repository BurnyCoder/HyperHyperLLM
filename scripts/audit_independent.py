"""Recompute every number cited in reports/reviews/13-independent-audit.md from archived results.

Run: uv run python scripts/audit_independent.py
Reads only results/ (per-story .npz scores, eval.json, train.json, analysis.json) and the
emission scales in the model code. It trains nothing and needs no GPU.
"""
import json
from pathlib import Path

import numpy as np

from hyperhyperllm.analysis import PAIRS, contrast, endpoint, seed_t
from hyperhyperllm.model import _decoder_stats

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"


def nll(rid):
    """Token-weighted test NLL of a run's primary endpoint (eval.json)."""
    return json.loads((RESULTS / rid / "eval.json").read_text(encoding="utf-8"))["nll"]


def main():
    analysis = json.loads((RESULTS / "analysis.json").read_text(encoding="utf-8"))
    rows = {c["name"]: c for c in analysis["comparisons"]}

    print("F4  story bootstrap vs seed-level paired t-interval (df=2)")
    for name, row in rows.items():
        s = row["seed_interval"]
        print(f"    {name:22s} delta {row['delta']:+.4f}  story [{row['low']:+.4f}, {row['high']:+.4f}]"
              f"  seed [{s['low']:+.4f}, {s['high']:+.4f}]  per-seed {[round(v, 4) for v in row['values']]}")

    print("F1  learning-rate sensitivity at seed 0 versus the primary effect")
    lr = {rid: (json.loads((RESULTS / rid / "train.json").read_text())["config"].get("lr"), nll(rid))
          for rid in ("13", "01", "14")}
    for rid, (rate, value) in lr.items():
        print(f"    run {rid}: lr {rate}  test NLL {value:.4f}")
    gain = lr["01"][1] - lr["14"][1]
    print(f"    0.001 -> 0.002 lowered NLL by {gain:.4f}; ratio to primary effect "
          f"{gain / rows['Prompt']['delta']:.1f}x")

    print("F2  swap interventions (positive = loss rose); units are disjoint story pairs")
    for key, row in sorted(analysis["interventions"].items()):
        if key.split("-")[1][:3] in ("E11", "E18", "E23"):
            d, _ = contrast(endpoint(key.split("-")[0], key.split("-")[1]), endpoint(key.split("-")[0]), True)
            print(f"    {key}: delta {row['delta']:+.4f} [{row['low']:+.4f}, {row['high']:+.4f}]"
                  f"  raised {int((d > 0).sum())}/{len(d)}")

    print("F6  direct minus matched direct (positive = matched start better)")
    diffs = [nll(f"{a:02}") - nll(f"{b:02}")
             for (_, a), (_, b) in zip(PAIRS["Prompt vs direct"], PAIRS["Prompt vs matched"], strict=True)]
    s = seed_t(diffs)
    print(f"    per seed {[round(v, 4) for v in diffs]}  mean {s['mean']:+.4f}  seed t [{s['low']:+.4f}, {s['high']:+.4f}]")

    print("F5  crossover inner fits: rows = targets, columns = code-seed assignment")
    inner = analysis["assignments"]["inner"]
    grid = np.array(inner["nll_grid"])
    for target, row, runs in zip(inner["targets"], grid, inner["runs"], strict=True):
        print(f"    target {target}: {np.round(row, 4).tolist()} runs {runs}  original {nll(target):.4f}")
    diag = np.diag(grid)
    off = grid[~np.eye(len(grid), dtype=bool)].reshape(len(grid), -1)
    print(f"    matched-seed minus original: {np.round(diag - [nll(t) for t in inner['targets']], 4).tolist()}")
    print(f"    mismatched minus matched (per target): {np.round(off - diag[:, None], 4).tolist()}")

    # Output-projection term only: h is held fixed. The prompt encoder (embedding, GRU,
    # condition projection) also trains, so h moves too and adds scale * (W + dW) * dh,
    # which this calculation does not bound.
    print("F3  Output-projection step term for the one-generator dense model (decoder = center + scale * W h),"
          " h held fixed")
    _, scale = _decoder_stats(False)
    width = 64  # RMS-normalized hidden width, so ||h||_1 <= sqrt(64) * ||h||_2 = 64
    print(f"    max emission scale {float(scale.max()):.4f}; |scale * dW * h| per step <= "
          f"{float(scale.max()) * width:.1f} * lr (direct: about 1 * lr, Kingma & Ba 2015, sec. 2.1);"
          " encoder updates that move h are not included")
    for rid in ("02", "04", "01", "68", "69"):
        print(f"    run {rid}: optimized parameters "
              f"{json.loads((RESULTS / rid / 'train.json').read_text())['params']:,}")


if __name__ == "__main__":
    main()
