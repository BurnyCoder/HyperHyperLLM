"""Token-weighted paired uncertainty with the story (or donor pair) as resampling unit."""
import numpy as np
from .study import RESULTS, RUNS, digest, groups, lineage, read


def paired(diff,count,relative=False):
    """Reuse the same draw stream. The numerator may be averaged across matched seeds."""
    if (diff.ndim != 1 or diff.shape != count.shape or not len(count)
            or not np.isfinite(diff).all() or not np.isfinite(count).all() or np.any(count <= 0)):
        raise ValueError("Invalid pairing or empty target")
    rng=np.random.default_rng(20261217)
    def ratio(a,b):
        return np.expm1(a/b) if relative else a/b
    estimates=[]
    for _ in range(100):
        ix=rng.integers(len(diff),size=(100,len(diff)))
        estimates.extend(ratio(diff[ix].sum(axis=1), count[ix].sum(axis=1)))
    low,high=np.quantile(estimates,[.025,.975])
    return {"delta":float(ratio(diff.sum(),count.sum())),"low":float(low),"high":float(high)}


def endpoint(rid,label=None):
    """Derive paths from the registered design, never from untrusted score metadata."""
    if label is None:
        label=next(x for x in groups(RUNS[rid]) if x[:3] in
                   ("E02","E03","E05","E06","E09","E14","E16","E21","E22"))
    return RESULTS/rid/(label.replace(":","-")+".npz")


def _verified(r, data):
    """Missing artifacts leave comparisons pending. Inconsistent artifacts stop reporting."""
    rid = r["id"]
    folder = RESULTS / rid
    ev = read(folder / "eval.json")
    if ev is None:
        return False
    train = read(folder / "train.json")
    if train is None or data is None:
        return False
    if ev.get("id") != rid or ev.get("lineage") != lineage(data, train, r):
        raise ValueError(f"{rid} evaluation lineage differs from its training or test manifest")

    # Verify even unpaired controls before accepting any endpoint of this run.
    expected = {endpoint(rid, label).name for label in groups(r)
                if not label.startswith(("E20.", "E24."))}
    scores = ev.get("scores")
    if not isinstance(scores, dict) or set(scores) != expected:
        raise ValueError(f"{rid} score manifest does not cover the registered endpoints")
    complete = True
    for filename in sorted(expected):
        path = folder / filename
        if not path.is_file():
            complete = False
        elif digest(path) != scores[filename]:
            raise ValueError(f"{rid}/{filename} SHA-256 mismatch")
    return complete


def contrast(a,b,swap=False):
    """Only token swaps permit a smaller denominator and an aligned reference."""
    with np.load(a) as aa,np.load(b) as bb:
        token_swap = a.name == "E18.0.npz"
        count = aa["count"].astype(float)
        expected = bb["count"]
        if token_swap:
            # Targets are right-padded, so each pair shares its shorter valid prefix.
            expected = np.repeat(expected.reshape(-1, 2).min(axis=1), 2)
        if not np.array_equal(count, expected) or token_swap != ("reference_loss" in aa):
            raise ValueError("Mismatched test populations")
        ref = aa["reference_loss"] if token_swap else bb["loss"]
        loss = aa["loss"].astype(float)
        if count.ndim != 1 or loss.shape != count.shape or ref.shape != count.shape:
            raise ValueError("Expected one loss and count per story")
        diff = loss - ref
        if swap:
            return diff.reshape(-1,2).sum(1),count.reshape(-1,2).sum(1)
        return diff,count


def _mean_contrast(pairs):
    """Averaging numerators is valid only with identical story denominators."""
    counts = pairs[0][1]
    if any(not np.array_equal(count, counts) for _, count in pairs):
        raise ValueError("Mismatched test populations across seeds or schedules")
    return np.mean([d for d, _ in pairs], axis=0), counts


# The arm table and contrasts must use the same registered pairings.
PAIRS = {
    "Prompt": [(1,4), (5,8), (9,12)],
    "Static": [(52,53), (54,55), (56,57)],
    "Token": [(60,61), (62,63), (64,65)],
    "Dense": [(68,69), (70,71), (72,73)],
    "Prompt vs direct": [(1,2), (5,6), (9,10)],
    "Prompt vs matched": [(1,3), (5,7), (9,11)],
}


def analyze():
    """Only final evaluations qualify. A partial seed panel is marked preliminary."""
    data = read(RESULTS / "data.json")
    complete = {rid for rid, r in RUNS.items() if _verified(r, data)}
    rows=[]
    collected={}
    def summary(title,table):
        if not table:
            return
        seeds=sorted(table)
        pairs=[table[i] for i in seeds]
        stats=paired(*_mean_contrast(pairs))
        values=[float(a.sum()/b.sum()) for a,b in pairs]
        decision="preliminary" if len(seeds)<3 else (
            "supports lower NLL" if stats["high"]<0 else
            "contradicts lower NLL" if stats["low"]>0 else "inconclusive")
        rows.append(dict(name=title,seeds=seeds,verdict=decision,**stats,values=values,
            sd=float(np.std(values,ddof=1)) if len(seeds)>1 else None,
            minimum=min(values),maximum=max(values),negative=sum(v<0 for v in values)))
    for title,pairs in PAIRS.items():
        table={}
        for i,(a,b) in enumerate(pairs):
            ids=[f"{n:02}" for n in (a,b)]
            if set(ids)<=complete:
                table[i]=contrast(*(endpoint(x) for x in ids))
            # Direct target replications are held back from seed analysis.
        summary(title,table)
        collected[title]=table
    joint={}
    for i in range(3):
        if all(i in collected[k] for k in ("Prompt","Static","Token")):
            joint[i]=_mean_contrast([collected[k][i] for k in ("Prompt","Static","Token")])
    summary("Mean across schedules",joint)
    extra={}
    for rid in sorted(complete):
        if rid.startswith("L"):
            continue
        for label in groups(RUNS[rid]):
            if label[:3] in ("E08","E11","E12","E13","E18","E19","E23"):
                d,c=contrast(endpoint(rid,label),endpoint(rid),label[:3] in ("E11","E18","E23"))
                extra[f"{rid}-{label}"]=paired(d,c)
    preservation={}
    if {"02", "06", "10", "18"} <= complete:
        for i,rid in enumerate(["02","06","10"]):
            d,c=contrast(endpoint("18",f"E06.{i}"),endpoint(rid))
            preservation[rid]=paired(d,c,relative=True)
        vals=preservation.values()
        preservation["verdict"]=("preserved" if all(v["high"]<=.05 for v in vals)
            else "contradicted" if any(v["low"]>.05 for v in vals) else "inconclusive")
    return rows,extra,preservation
