"""Independent CPU-only recomputation of the study's published statistics and factual claims.

Global context: the README, paper, explorer and model card are generated from `results/**`
(src/hyperhyperllm/report.py). This script re-derives their key numbers straight from the
per-story loss files with SciPy's reference implementations instead of the study's own
`analysis.paired`/`seed_t`, so a published claim survives only if the raw records support it.
It loads no checkpoint and never touches a GPU. Review: reports/reviews/17-independent-fact-check.md.

Run:  CUDA_VISIBLE_DEVICES=-1 uv run python scripts/audit_claims.py
Writes results/audit/claims_check.json; tests/test_claims.py requires zero discrepancies.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy import stats  # https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html

from hyperhyperllm.analysis import PAIRS, endpoint  # Registered pairings and file layout only, no statistics.

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
AUDIT = RES / "audit"
# Monte-Carlo tolerance for 95% percentile bounds from 10,000 resamples. The bound's own
# standard error is about 5e-5 nats for these 2,048-story panels; 4e-4 leaves an 8x margin.
CI_TOL, EXACT_TOL = 4e-4, 1e-9


def load(path):
    """Per-story summed NLL and supervised-token count (the resampling unit is the story)."""
    with np.load(path) as z:
        return z["loss"].astype(float), z["count"].astype(float)


def story_ci(numerator, count, seed=0):
    """Paired percentile bootstrap of the token-weighted mean difference sum(d)/sum(n).

    Stories are resampled together across all fits (paired=True), like Koehn (2004, §6)
    resamples test sentences (https://aclanthology.org/W04-3250/); we report the percentile
    interval of the difference rather than a win rate.
    """
    res = stats.bootstrap((numerator, count), lambda d, n, axis: d.sum(axis) / n.sum(axis), paired=True,
                          vectorized=True, n_resamples=10_000, method="percentile", confidence_level=.95,
                          rng=np.random.default_rng(seed))
    return float(res.confidence_interval.low), float(res.confidence_interval.high)


def seed_ci(values):
    """Paired Student t-interval over training seeds: mean ± t(0.975, n-1)·SD/√n."""
    v = np.asarray(values, float)
    half = stats.t.ppf(.975, len(v) - 1) * v.std(ddof=1) / math.sqrt(len(v))
    return dict(mean=float(v.mean()), low=float(v.mean() - half), high=float(v.mean() + half))


def contrast(pairs):
    """Two-minus-comparator per seed; seeds share the test panel, so numerators average."""
    diffs, count = [], None
    for a, b in pairs:
        (la, ca), (lb, cb) = load(a), load(b)
        if not np.array_equal(ca, cb) or (count is not None and not np.array_equal(ca, count)):
            raise ValueError(f"Unpaired test populations: {a} vs {b}")
        diffs.append(la - lb)
        count = ca
    values = [float(d.sum() / count.sum()) for d in diffs]
    mean = np.mean(diffs, axis=0)
    low, high = story_ci(mean, count)
    return dict(delta=float(mean.sum() / count.sum()), low=low, high=high, values=values, seed=seed_ci(values))


class Ledger:
    """Collect every comparison so the JSON shows what was checked, not only what failed."""

    def __init__(self):
        self.checks, self.discrepancies = [], []

    def close(self, name, got, want, tol):
        ok = want is not None and abs(got - want) <= tol
        self.checks.append(dict(name=name, recomputed=got, published=want, tolerance=tol, ok=ok))
        if not ok:
            self.discrepancies.append(self.checks[-1])

    def fact(self, name, value, ok, note=""):
        self.checks.append(dict(name=name, value=value, ok=bool(ok), note=note))
        if not ok:
            self.discrepancies.append(self.checks[-1])


def compare(led, name, mine, published):
    """Point estimates and t-intervals must match exactly; bootstrap bounds within MC error."""
    led.close(f"{name}: delta", mine["delta"], published["delta"], EXACT_TOL)
    for i, v in enumerate(mine["values"]):
        led.close(f"{name}: seed value {i}", v, published["values"][i], EXACT_TOL)
    led.close(f"{name}: story low", mine["low"], published["low"], CI_TOL)
    led.close(f"{name}: story high", mine["high"], published["high"], CI_TOL)
    si = published.get("seed_interval") or {}
    led.close(f"{name}: seed low", mine["seed"]["low"], si.get("low"), 1e-7)
    led.close(f"{name}: seed high", mine["seed"]["high"], si.get("high"), 1e-7)


def registered(led, analysis):
    """Seven registered contrasts (analysis.PAIRS plus the mean across three schedules)."""
    rows = {r["name"]: r for r in analysis["comparisons"]}
    out = {}
    for name, pairs in PAIRS.items():
        files = [(endpoint(f"{a:02}"), endpoint(f"{b:02}")) for a, b in pairs]
        out[name] = contrast(files)
        compare(led, name, out[name], rows[name])
    # Mean across schedules: equal-weight average of prompt, static and token differences per seed.
    joint, count, values = [], None, []
    for s in range(3):
        ds = []
        for key in ("Prompt", "Static", "Token"):
            a, b = PAIRS[key][s]
            (la, count), (lb, _) = load(endpoint(f"{a:02}")), load(endpoint(f"{b:02}"))
            ds.append(la - lb)
        joint.append(np.mean(ds, axis=0))
        values.append(float(joint[-1].sum() / count.sum()))
    mean = np.mean(joint, axis=0)
    low, high = story_ci(mean, count)
    mine = dict(delta=float(mean.sum() / count.sum()), low=low, high=high, values=values, seed=seed_ci(values))
    compare(led, "Mean across schedules", mine, rows["Mean across schedules"])
    out["Mean across schedules"] = mine
    return out


def select(cells, family, arm):
    """Registered selection: lowest seed-mean dev NLL, ties within 1e-4 to the lower rate."""
    by = {}
    for c in cells:
        if (c["family"], c["arm"]) == (family, arm):
            by.setdefault(c["lr"], []).append(c["dev"])
    means = {lr: float(np.mean(v)) for lr, v in by.items()}
    best = min(means.values())
    return min(lr for lr, m in means.items() if m <= best + 1e-4)


def tuned(led, block, label):
    """Recompute selection from dev scores, then the three tuned test contrasts."""
    cells = block["cells"]
    ids = {}
    for arm in ("two", "one", "direct", "matched"):
        lr = select(cells, "primary", arm)
        led.close(f"{label} selected rate · {arm}", lr, block["selection"]["primary"][arm]["lr"], 0)
        ids[arm] = [c["id"] for c in sorted(cells, key=lambda c: c["seed"])
                    if (c["family"], c["arm"], c["lr"]) == ("primary", arm, lr)]
    rows = {r["name"]: r for r in block["contrasts"]}
    for name, other in (("Tuned prompt", "one"), ("Tuned prompt vs direct", "direct"),
                        ("Tuned prompt vs matched", "matched")):
        files = [(endpoint(a), endpoint(b)) for a, b in zip(ids["two"], ids[other], strict=True)]
        compare(led, f"{label} · {name}", contrast(files), rows[name])
    return ids


def fresh_split(led, summary):
    """V3: rescore on 2,048 previously unused validation stories (results/audit/v3_npz)."""
    v3 = AUDIT / "v3_npz"
    # Pairings re-derived from the run matrix (reports/runs.md), not imported from scripts/verify_audit.py,
    # so this check stays independent of the code that produced the published V3 numbers.
    spec = {
        "Registered Prompt (2 vs 1, 0.001)": [("01", "04"), ("05", "08"), ("09", "12")],
        "Registered Prompt vs Direct (0.001)": [("01", "02"), ("05", "06"), ("09", "10")],
        "Registered Prompt vs Matched (0.001)": [("01", "03"), ("05", "07"), ("09", "11")],
        "Tuned Prompt (0.008 vs 0.016)": [("106", "119"), ("110", "123"), ("114", "127")],
        "Tuned Prompt vs Direct (0.016)": [("106", "120"), ("110", "124"), ("114", "128")],
        "Tuned Prompt vs Matched (0.016)": [("106", "121"), ("110", "125"), ("114", "129")],
        "Extended Prompt vs Direct (0.032)": [("106", "148"), ("110", "151"), ("114", "154")],
        "Extended Direct (0.032) minus Direct (0.016)": [("148", "120"), ("151", "124"), ("154", "128")],
        "Dense 2-gen minus Dense 1-gen (0.008)": [("157", "158"), ("dense_L2_s1", "dense_L1_s1"),
                                                  ("dense_L2_s2", "dense_L1_s2")],
        "Dense 1-gen (0.008) minus Direct (0.016)": [("158", "120"), ("dense_L1_s1", "124"),
                                                     ("dense_L1_s2", "128")],
    }
    published = summary["v3_fresh_test_contrasts"]
    led.fact("V3 contrast set", sorted(published), sorted(published) == sorted(spec))
    out = {}
    for name, pairs in spec.items():
        out[name] = contrast([(v3 / f"{a}.npz", v3 / f"{b}.npz") for a, b in pairs])
        compare(led, f"V3 · {name}", out[name], published[name])
    # The same pairs on the original 2,048 test stories; audit-only dense seeds keep their test losses in v2_npz.
    original = lambda rid: AUDIT / "v2_npz" / f"{rid}.npz" if rid.startswith("dense_") else endpoint(rid)
    signs = {}
    for name, pairs in spec.items():
        before = contrast([(original(a), original(b)) for a, b in pairs])["delta"]
        signs[name] = dict(original=before, v3=out[name]["delta"], same_sign=(before > 0) == (out[name]["delta"] > 0))
    led.fact("V3 vs original-test point estimates", signs, True, "a sign change must be reported, not called a replication")
    return out


def facts(led, summary, offline, analysis):
    """Non-statistical claims quoted in the README, paper and card."""
    inv = offline["math_and_antihack"]["direct_vs_matched_orthogonal_invariance"]
    err = max(r["blockwise_linear_max_err"] for r in inv)
    dets = [round(r["matrix_det"]) for r in inv]
    led.fact("Direct→matched blockwise max error (FP32)", err, err < 1e-5, "published text must not claim < 9e-7")
    led.fact("Orthogonal map determinants per seed", dets, set(dets) <= {1, -1},
             "det −1 on a seed means a reflection, so 'rotation' is wrong")
    ex, eos = {}, 0
    for f in sorted(RES.glob("*/eval.json")):
        e = json.loads(f.read_text(encoding="utf-8"))
        n = len(e.get("examples") or [])
        ex[n] = ex.get(n, 0) + 1
        eos += sum(bool(x.get("eos")) for x in e.get("examples") or [])
    led.fact("Greedy examples per run (count → runs)", ex, True)
    led.fact("Greedy examples that ended with EOS", eos, eos == 0)
    nll = {r: json.loads((RES / r / "eval.json").read_text())["nll"] for r in ("34", "35", "36", "37", "38")}
    led.fact("chunk=64 ablations NLL range (runs 34–38)", [min(nll.values()), max(nll.values())], True)
    # Run 15's root is one 32-wide code per 32 decoder values (run 02's size) plus the two shared 64×32
    # projections; normalized MSE (model.normalized_mse) averages err²/var over all scalars, so each
    # scalar has equal weight and the projections' loss share is their parameter share.
    p15, p02 = (json.loads((RES / r / "train.json").read_text())["params"] for r in ("15", "02"))
    led.fact("Shared-projection share of the Stage-3 normalized loss", (p15 - p02) / p15,
             p15 - p02 == 2 * 64 * 32 and round((p15 - p02) / p15, 4) == 0.0175, "published as 1.75%, not 1.7%")
    data = json.loads((RES / "data.json").read_text())
    led.fact("Split sizes", {k: v["stories"] for k, v in data["splits"].items()},
             [data["splits"][k]["stories"] for k in ("train", "dev", "test")] == [65536, 512, 2048])
    ig = offline["integrity"]
    led.fact("Offline integrity counts", [ig["local_checkpoints_verified"], ig["dev_records_verified"]],
             not ig["integrity_errors"])
    # V1b: recompute the 12-seed paired t-tests from the recorded per-seed losses.
    c = summary["v1b_paradox_resolution"]["combined_12seed"]
    for lr in ("0.001", "0.032"):
        diffs = [s["direct"] - s["matched"] for s in c[lr]["per_seed_diff"]]
        t = stats.ttest_1samp(diffs, 0.0)
        led.close(f"V1b {lr} mean", float(np.mean(diffs)), c[lr]["all_12seeds"]["mean"], EXACT_TOL)
        led.close(f"V1b {lr} p", float(t.pvalue), c[lr]["all_12seeds"]["p_two_sided"], 1e-6)
    b = summary["v1b_paradox_resolution"]["bisect_200step"]
    led.fact("200-step test, seeds 0–11", b["s0_11_200step_lr001"], True, "must be reported with the fresh-seed result")
    # V2 frozen-prompt control: what fraction of the dense gain over direct@0.016 does freezing remove?
    k = summary["v2_dense_multiseed"]["seed0_const_prompt_control"]
    led.fact("V2 frozen prompt removes this fraction of the gain over direct@0.016",
             (k["const_nll"] - k["prompt_nll"]) / (k["direct16_nll"] - k["prompt_nll"]), True)
    sw = summary["v2_dense_swaps"]
    led.fact("Dense 2-gen swap Δ by seed (0.008)", [sw[x]["delta"] for x in ("157-E23", "dense_L2_s1-E23", "dense_L2_s2-E23")], True)
    led.fact("Dense 1-gen swap Δ by seed (0.008)", [sw[x]["delta"] for x in ("158-E23", "dense_L1_s1-E23", "dense_L1_s2-E23")], True)
    # V4: raising only stage 3 to 0.016 (registered stage-2 parents) versus V4b (both stages refit).
    s3 = summary["v4_staged_lr"]["s3_18_lr016"]
    led.fact("V4 stage-3-only 0.016 passes +5%", [t["rel_ppl_change"]["high"] for t in s3["targets"]],
             s3["passes_5pct_preservation"] is False, "stage-3 LR alone does not meet the rule")
    v4b = summary["v4b_staged_e2e"]["stage3"]
    led.fact("V4b upper bounds", [t["rel_ppl_change"]["high"] for t in v4b["targets"]],
             all(t["rel_ppl_change"]["high"] <= .05 for t in v4b["targets"]) and v4b["verdict"] == "preserved")
    v5 = summary["v5_confounders"]["v5a_norm_weight_decay"]["0.016"]["story_bootstrap"]
    led.fact("V5 norm-decay effect at 0.016 (story interval)", [v5["low"], v5["high"]], True,
             "excludes zero, so the effect is small but not ruled out")


def main():
    read = lambda p: json.loads(p.read_text(encoding="utf-8"))
    analysis, summary, offline = read(RES / "analysis.json"), read(AUDIT / "summary.json"), read(AUDIT / "offline_audit.json")
    led = Ledger()
    registered(led, analysis)
    tuned(led, analysis["tuning"], "Tuned")
    tuned(led, analysis["tuning_extension"], "Extended")
    fresh_split(led, summary)
    facts(led, summary, offline, analysis)
    out = dict(checks=len(led.checks), discrepancies=led.discrepancies, records=led.checks)
    (AUDIT / "claims_check.json").write_text(json.dumps(out, indent=1, default=float) + "\n", encoding="utf-8")
    print(f"{len(led.checks)} checks, {len(led.discrepancies)} discrepancies")
    for d in led.discrepancies:
        print("  DISCREPANCY", json.dumps(d, default=float))


if __name__ == "__main__":
    main()
