"""Print every number cited in reports/reviews/14-tuning-review.md from results/analysis.json.

Run: uv run python scripts/tuning_review.py   (after `uv run hyperhyperllm report`)
Reads only archived results. It trains nothing and needs no GPU.
"""
import json
from pathlib import Path

import numpy as np

RESULTS = Path(__file__).resolve().parents[1] / "results"


def main():
    t = json.loads((RESULTS / "analysis.json").read_text(encoding="utf-8"))["tuning"]
    cells = t["cells"]
    status = {}
    for c in cells:
        status[c["status"]] = status.get(c["status"], 0) + 1
    print("cells by status", status)

    print("\nper-family, per-arm development and test NLL (seed mean) by rate")
    for fam in ("primary", "static", "dense"):
        for arm in ("two", "one", "direct", "matched"):
            own = [c for c in cells if c["family"] == fam and c["arm"] == arm]
            if not own:
                continue
            for lr in sorted({c["lr"] for c in own}):
                at = [c for c in own if c["lr"] == lr]
                dev = [c["dev"] for c in at if c["dev"] is not None]
                test = [c["test"] for c in at if c["test"] is not None]
                print(f"  {fam:7s} {arm:7s} lr {lr:<8g} dev {np.mean(dev) if dev else float('nan'):.4f} "
                      f"test {np.mean(test) if test else float('nan'):.4f} "
                      f"ids {[c['id'] for c in at]} {[c['status'] for c in at]}")

    print("\nselections (development) and what the test set would have chosen")
    for fam, arms in t["selection"].items():
        for arm, pick in arms.items():
            if not pick:
                print(f"  {fam} {arm}: pending")
                continue
            own = [c for c in cells if c["family"] == fam and c["arm"] == arm and c["test"] is not None]
            by_test = {}
            for c in own:
                by_test.setdefault(c["lr"], []).append(c["test"])
            test_pick = min(by_test, key=lambda lr: np.mean(by_test[lr])) if by_test else None
            print(f"  {fam} {arm}: dev-selected {pick['lr']} (edge {pick['edge']}), test-best {test_pick}, "
                  f"dev means {{{', '.join(f'{k}: {v:.4f}' for k, v in pick['means'].items())}}}")

    print("\ntuned contrasts")
    for c in t["contrasts"]:
        s = c["seed_interval"]
        print(f"  {c['name']}: rates {c['lr']} delta {c['delta']:+.4f} story [{c['low']:+.4f}, {c['high']:+.4f}] "
              f"seed [{s['low']:+.4f}, {s['high']:+.4f}] per-seed {[round(v, 4) for v in c['values']]} {c['verdict']}")

    print("\nhypotheses")
    for k, h in t["hypotheses"].items():
        print(f"  {k}: {h}")
    print("\nrepeat checks", t["checks"])
    print("dev-test agreement", t.get("agreement"))

    print("\nprompt swaps by rate (two-generator fits)")
    for key, s in sorted(t.get("swaps", {}).items(), key=lambda kv: (kv[1]["lr"], kv[1]["seed"])):
        print(f"  {key}: lr {s['lr']:g} seed {s['seed']} delta {s['delta']:+.4f} "
              f"[{s['low']:+.4f}, {s['high']:+.4f}] raised {s['raised']}/{s['units']}")

    print("\narm spread in test NLL")
    main_arms = t["arms"].get("primary", {})
    for k, a in main_arms.items():
        print(f"  {k}: tuned {a['test']:.4f} at {a['lr']} vs registered {a['registered_test']:.4f} "
              f"(change {a['test'] - a['registered_test']:+.4f})")


if __name__ == "__main__":
    main()
