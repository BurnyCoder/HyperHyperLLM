"""Token-weighted paired uncertainty with the story (or donor pair) as resampling unit."""
import functools
from pathlib import Path
import numpy as np
from .study import RESULTS, RUNS, groups, read


def paired(diff,count,relative=False):
    """Reuse the same draw stream. The numerator may be averaged across matched seeds."""
    if len(diff)!=len(count) or np.any(count<=0):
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
    if label is None:
        label=next(x for x in groups(RUNS[rid]) if x[:3] in
                   ("E02","E03","E05","E06","E09","E14","E16","E21","E22"))
    return RESULTS/rid/(label.replace(":","-")+".npz")


def contrast(a,b,swap=False):
    with np.load(a) as aa,np.load(b) as bb:
        ref=aa["reference_loss"] if "reference_loss" in aa else bb["loss"]
        if "reference_loss" not in aa and not np.array_equal(aa["count"],bb["count"]):
            raise ValueError("Mismatched test populations")
        diff=aa["loss"].astype(float)-ref
        count=aa["count"].astype(float)
        if swap:
            return diff.reshape(-1,2).sum(1),count.reshape(-1,2).sum(1)
        return diff,count


def analyze():
    """Only final evaluations qualify. A partial seed panel is marked preliminary."""
    complete={rid for rid in RUNS if (RESULTS/rid/"eval.json").exists()}
    contrasts={"Prompt":[(1,4),(5,8),(9,12)],"Static":[(52,53),(54,55),(56,57)],
               "Token":[(60,61),(62,63),(64,65)],"Dense":[(68,69),(70,71),(72,73)],
               "Prompt vs direct":[(1,2),(5,6),(9,10)],
               "Prompt vs matched":[(1,3),(5,7),(9,11)]}
    rows=[]
    collected={}
    def summary(title,table):
        if not table:
            return
        seeds=sorted(table)
        pairs=[table[i] for i in seeds]
        assert all(np.array_equal(k[1],pairs[0][1]) for k in pairs)
        stats=paired(np.mean([k[0] for k in pairs],axis=0),pairs[0][1])
        values=[float(a.sum()/b.sum()) for a,b in pairs]
        decision="preliminary" if len(seeds)<3 else (
            "supports lower NLL" if stats["high"]<0 else
            "contradicts lower NLL" if stats["low"]>0 else "inconclusive")
        rows.append(dict(name=title,seeds=seeds,verdict=decision,**stats,values=values,
            sd=float(np.std(values,ddof=1)) if len(seeds)>1 else None,
            minimum=min(values),maximum=max(values),negative=sum(v<0 for v in values)))
    for title,pairs in contrasts.items():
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
            joint[i]=(np.mean([collected[k][i][0] for k in ("Prompt","Static","Token")],axis=0),
                      collected["Prompt"][i][1])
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
    if "18" in complete:
        for i,rid in enumerate(["02","06","10"]):
            d,c=contrast(endpoint("18",f"E06.{i}"),endpoint(rid))
            preservation[rid]=paired(d,c,relative=True)
        vals=preservation.values()
        preservation["verdict"]=("preserved" if all(v["high"]<=.05 for v in vals)
            else "contradicted" if any(v["low"]>.05 for v in vals) else "inconclusive")
    return rows,extra,preservation
