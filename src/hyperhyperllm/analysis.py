"""Token-weighted paired uncertainty with the story (or donor pair) as resampling unit."""
import itertools
import numpy as np
from .study import RESULTS, RUNS, digest, groups, lineage, primary, read, registered, unresolved

# Two-sided 95% Student t quantile t(0.975, df=2) for three matched training seeds.
# NIST/SEMATECH e-Handbook table 1.3.6.7.2: https://www.itl.nist.gov/div898/handbook/eda/section3/eda3672.htm
# t(0.975, df=2). For two degrees of freedom the t CDF is 1/2 + t / (2 sqrt(2 + t^2)), so the quantile
# solves t / sqrt(2 + t^2) = 0.95 in closed form; it rounds to the NIST table value 4.303
# (https://en.wikipedia.org/wiki/Student%27s_t-distribution, https://www.itl.nist.gov/div898/handbook/eda/section3/eda3672.htm).
T975 = {2: 0.95 * (2 / (1 - 0.95 ** 2)) ** 0.5}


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


def seed_t(values):
    """Paired t-interval across training seeds: mean ± t(0.975, n-1) · SD / sqrt(n).

    Complements the story bootstrap, which holds the fitted models fixed. With three
    seeds it has two degrees of freedom and is wide by construction.
    """
    v=np.asarray(values,dtype=float)
    if len(v)-1 not in T975 or not np.isfinite(v).all():
        return None
    mean,sd=float(v.mean()),float(v.std(ddof=1))
    half=float(T975[len(v)-1]*sd/np.sqrt(len(v)))
    return {"mean":mean,"sd":sd,"low":mean-half,"high":mean+half,"df":len(v)-1}


def decision(stats,seeds):
    """Registered rule: a 95% interval wholly below zero supports lower NLL with two generators."""
    if seeds<3:
        return "preliminary"
    return ("supports lower NLL" if stats["high"]<0 else
            "contradicts lower NLL" if stats["low"]>0 else "inconclusive")


def endpoint(rid,label=None):
    """Derive paths from the registered design, never from untrusted score metadata."""
    if label is None:
        label=primary(RUNS[rid])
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


def intervention(rid, label):
    """Paired effect of one intervention plus how many stories (or swap pairs) got worse.

    The count shows whether a mean shift is broad or carried by a few units.
    """
    d, c = contrast(endpoint(rid, label), endpoint(rid), label[:3] in ("E11", "E18", "E23"))
    return dict(paired(d, c), raised=int((d > 0).sum()), units=len(d))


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
        rows.append(dict(name=title,seeds=seeds,verdict=decision(stats,len(seeds)),**stats,values=values,
            sd=float(np.std(values,ddof=1)) if len(seeds)>1 else None,
            minimum=min(values),maximum=max(values),negative=sum(v<0 for v in values),
            seed_interval=seed_t(values)))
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
        # Tuning runs report their swaps inside tuning(); this table keeps the registered panel.
        if rid.startswith("L") or not registered(RUNS[rid]):
            continue
        for label in groups(RUNS[rid]):
            if label[:3] in ("E08","E11","E12","E13","E18","E19","E23"):
                extra[f"{rid}-{label}"]=intervention(rid,label)
    preservation={}
    if {"02", "06", "10", "18"} <= complete:
        for i,rid in enumerate(["02","06","10"]):
            d,c=contrast(endpoint("18",f"E06.{i}"),endpoint(rid))
            preservation[rid]=paired(d,c,relative=True)
        vals=preservation.values()
        preservation["verdict"]=("preserved" if all(v["high"]<=.05 for v in vals)
            else "contradicted" if any(v["low"]>.05 for v in vals) else "inconclusive")
    return rows,extra,preservation


# Learning-rate tuning amendment (reports/amendment-tuning.md). Families group the
# registered 0.001 fits with the tuning cells of the same arm. Selection reads dev only.
FAMILIES = ("primary", "static", "dense")
ARM_LABELS = {"two": "HyperHyperLLM · two generators", "one": "HyperLLM · one generator",
              "direct": "Direct Transformer", "matched": "Direct · matched start"}
TIE = 1e-4  # Ties in mean development NLL go to the lower rate.


def family(r):
    """Tuning family and arm of a run, or None for runs outside every tuning grid."""
    if r.get("large") or r["mode"] in ("staged", "token"):
        return None
    if r["mode"] == "direct":
        fam, arm = "primary", "matched" if r.get("matched") else "direct"
    else:
        fam = "dense" if r.get("generator") == "dense" else "primary" if r["mode"] == "prompt" else "static"
        arm = "two" if r["levels"] == 2 else "one"
    if r.get("tuning"):
        return (fam, arm) if r["tuning"] == fam else None
    seeds = (0, 1, 2) if fam == "primary" else (0,)
    if registered(r) and r["lr"] == .001 and r["seed"] in seeds:
        return fam, arm
    return None


def cells(rungs=(0,)):
    """Every grid cell with its development score, held-out score and status.

    `rungs` picks the grid: (0,) is the tuning amendment as registered; (0, 1, 2) adds the
    upward extension (reports/amendment-tuning-extension.md), keeping rung-2 runs only
    where its rule required them.
    """
    data = read(RESULTS / "data.json")
    out = []
    for rid, r in RUNS.items():
        key = family(r)
        rung = r.get("extension", 0)
        if key is None or rung not in rungs or (rung == 2 and not needed(rid)):
            continue
        dev = read(RESULTS / rid / "dev.json")
        cell = dict(family=key[0], arm=key[1], seed=r["seed"], lr=r["lr"], id=rid,
                    dev=dev["nll"] if dev else None, test=None, accuracy=None)
        if unresolved(RESULTS / rid):
            cell["status"] = "failed"
        elif dev and _verified(r, data):
            ev = read(RESULTS / rid / "eval.json")
            cell.update(status="complete", test=ev["nll"], accuracy=ev["accuracy"])
            # Registered rule: a fit whose monitored development loss never fell below its
            # step-zero value made no development improvement and counts as +inf.
            # Note: train.py enforces final dev_loss >= step-0 (exit code 3), while this
            # analysis gate enforces min(logged[1:]) >= step-0; neither triggered on any
            # completed run across the 164-run study (verified in results/audit/offline_audit.json).
            dev_curve = [h["dev_loss"] for h in (read(RESULTS / rid / "train.json") or {}).get("history", [])
                         if "dev_loss" in h]
            if len(dev_curve) > 1 and min(dev_curve[1:]) >= dev_curve[0]:
                cell["status"] = "no improvement"
        else:
            cell["status"] = "pending"
        out.append(cell)
    return out


def extend(table, top):
    """Extension rung-2 rule: extend an arm only if it selects its rung-1 rate `top`.

    None while the arm's cells are pending, so nothing is decided on partial evidence.
    """
    chosen = select(table)
    return None if chosen is None else chosen["lr"] == top


def needed(rid):
    """Whether extension rung-2 run `rid` is required by the registered rule (None: undecided)."""
    r = RUNS[rid]
    if r.get("extension") != 2:
        return r.get("extension") == 1 or None
    fam, arm = family(r)
    table = {}
    for c in cells((0, 1)):
        if (c["family"], c["arm"]) == (fam, arm):
            dev = (float("inf") if c["status"] in ("failed", "no improvement")
                   else c["dev"] if c["status"] == "complete" else None)
            table.setdefault(c["lr"], []).append(dev)
    top = max(x["lr"] for x in RUNS.values() if x.get("extension") == 1 and family(x) == (fam, arm))
    return extend(table, top)


def select(table, tie=TIE):
    """Lowest seed-mean development NLL. Failed fits count as +inf; ties go to the lower rate.

    `table` maps rate -> list of per-seed development NLL (None while pending).
    Returns None while any cell is pending.
    """
    if any(v is None for values in table.values() for v in values):
        return None
    means = {lr: float(np.mean(values)) for lr, values in table.items()}
    best = min(means.values())
    if not np.isfinite(best):
        return dict(lr=None, dev=best, means=means, edge=False)
    lr = min(x for x, m in means.items() if m <= best + tie)
    return dict(lr=lr, dev=means[lr], means=means, edge=lr in (min(means), max(means)))


def _average_ranks(values):
    """Compute 1-based midranks (average ranks for ties) in pure NumPy.

    Local explanation: sorts `values`, groups equal elements by run boundaries,
    and assigns every member of a tie group the midpoint of its 1-based positions.
    Global context: matches SciPy's `scipy.stats.rankdata(v, method='average')`
    used by standard Spearman rank correlation:
    https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html
    """
    arr = np.asarray(values, dtype=float)
    order = np.argsort(arr, kind="mergesort")
    sorted_arr = arr[order]
    n = len(sorted_arr)
    ranks = np.empty(n, dtype=float)
    # Identify indices where consecutive sorted values change to find tie blocks.
    edges = np.flatnonzero(np.concatenate(([True], sorted_arr[1:] != sorted_arr[:-1], [True])))
    for start, stop in itertools.pairwise(edges):
        # 1-based average position of indices [start, stop - 1] is 0.5 * (start + stop + 1).
        ranks[order[start:stop]] = 0.5 * (start + stop + 1)
    return ranks


def _spearman(x, y):
    """Tie-aware Spearman rank correlation (Pearson correlation of average ranks).

    Global context: handles both continuous scores without ties and discrete/tied
    scores identically to `scipy.stats.spearmanr`:
    https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html
    """
    rx, ry = _average_ranks(x), _average_ranks(y)
    return float(np.corrcoef(rx, ry)[0, 1])


def tuning(rungs=(0,)):
    """Selections, tuned held-out contrasts, prespecified hypotheses and repeat checks."""
    grid = cells(rungs)
    if not any(c["id"] for c in grid if RUNS[c["id"]].get("tuning")):
        return {}
    by = {}
    for c in grid:
        dev = (float("inf") if c["status"] in ("failed", "no improvement")
               else c["dev"] if c["status"] == "complete" else None)
        by.setdefault((c["family"], c["arm"]), {}).setdefault(c["lr"], {})[c["seed"]] = (dev, c)
    selection, arms = {}, {}
    for (fam, arm), rates in sorted(by.items()):
        table = {lr: [v[0] for _, v in sorted(seeds.items())] for lr, seeds in sorted(rates.items())}
        chosen = select(table)
        selection.setdefault(fam, {})[arm] = chosen
        if chosen and chosen["lr"] is not None:
            fits = [v[1] for _, v in sorted(rates[chosen["lr"]].items())]
            base = [v[1] for _, v in sorted(rates.get(.001, {}).items())]
            arms.setdefault(fam, {})[arm] = dict(
                label=ARM_LABELS[arm], lr=chosen["lr"], ids=[c["id"] for c in fits],
                test=float(np.mean([c["test"] for c in fits])),
                accuracy=float(np.mean([c["accuracy"] for c in fits])),
                registered_ids=[c["id"] for c in base],
                registered_test=float(np.mean([c["test"] for c in base])) if base and all(
                    c["test"] is not None for c in base) else None)
    result = dict(grid={fam: sorted({c["lr"] for c in grid if c["family"] == fam}) for fam in FAMILIES},
                  cells=grid, selection=selection, arms=arms, contrasts=[], hypotheses={}, checks=[])
    main = arms.get("primary", {})
    if {"two", "one", "direct", "matched"} <= set(main):
        for title, other in (("Tuned prompt", "one"), ("Tuned prompt vs direct", "direct"),
                             ("Tuned prompt vs matched", "matched")):
            pairs = [contrast(endpoint(a), endpoint(b))
                     for a, b in zip(main["two"]["ids"], main[other]["ids"], strict=True)]
            stats = paired(*_mean_contrast(pairs))
            values = [float(d.sum() / n.sum()) for d, n in pairs]
            result["contrasts"].append(dict(
                name=title, seeds=[0, 1, 2], verdict=decision(stats, 3), **stats, values=values,
                lr=[main["two"]["lr"], main[other]["lr"]], seed_interval=seed_t(values)))
        tuned = [a["test"] for a in main.values()]
        registered_spread = [a["registered_test"] for a in main.values()]
        dense_one = [read(RESULTS / f"{b:02}" / "eval.json")["nll"] for _, b in PAIRS["Dense"]]
        direct0 = main["direct"]["registered_test"]
        target = direct0 - .5 * (direct0 - float(np.mean(dense_one)))
        result["hypotheses"] = {
            "H1": dict(claim="Every arm selects a peak rate above 0.001",
                       selected={k: v["lr"] for k, v in main.items()},
                       holds=all(v["lr"] > .001 for v in main.values())),
            "H2": dict(claim="Spread of arm mean test NLL shrinks after tuning",
                       registered=max(registered_spread) - min(registered_spread),
                       tuned=max(tuned) - min(tuned),
                       holds=max(tuned) - min(tuned) < max(registered_spread) - min(registered_spread)),
            "H3": dict(claim="Tuned direct closes at least half the gap to dense one-generator",
                       threshold=target, dense_one=float(np.mean(dense_one)), direct_registered=direct0,
                       direct_tuned=main["direct"]["test"], holds=main["direct"]["test"] <= target),
        }
        done = [c for c in grid if c["family"] == "primary" and c["test"] is not None]
        result["agreement"] = dict(cells=len(done), spearman=_spearman(
            [c["dev"] for c in done], [c["test"] for c in done]))
    for rid, r in RUNS.items():
        if "check" in r and read(RESULTS / rid / "eval.json") and read(RESULTS / r["check"] / "eval.json"):
            a, b = (read(RESULTS / k / "eval.json")["nll"] for k in (rid, r["check"]))
            result["checks"].append(dict(id=rid, reference=r["check"], nll=a, reference_nll=b,
                                         difference=a - b, holds=abs(a - b) <= .005))
    # Prompt swaps at other rates test whether context use depends on the step size.
    result["swaps"] = {f"{c['id']}-{label}": dict(intervention(c["id"], label), lr=c["lr"], seed=c["seed"])
                       for c in grid if c["test"] is not None and c["arm"] == "two"
                       for label in groups(RUNS[c["id"]]) if label[:3] in ("E11", "E23")}
    return result


def extension():
    """The upward grid extension, with its own predictions P1-P3, or {} before its first fit."""
    ids = [rid for rid, r in RUNS.items() if r.get("extension")]
    if not any((RESULTS / rid / "dev.json").exists() for rid in ids):
        return {}
    result = tuning((0, 1, 2))
    result["needed"] = {rid: needed(rid) for rid in ids if RUNS[rid]["extension"] == 2}
    sel, rows = result["selection"], {c["name"]: c for c in result["contrasts"]}
    dense = [v["lr"] for v in sel.get("dense", {}).values() if v]
    primary = {k: v["lr"] for k, v in sel.get("primary", {}).items() if v}
    complete = len(rows) == 3 and len(primary) == 4 and len(dense) == 2 and None not in result["needed"].values()
    result["hypotheses"] = {
        "P1": dict(claim="All three extended contrasts still contradict lower NLL with two generators",
                   verdicts={k: v["verdict"] for k, v in rows.items()},
                   holds=complete and all(v["verdict"] == "contradicts lower NLL" for v in rows.values())),
        "P2": dict(claim="No primary arm selects 0.064", selected=primary,
                   holds=complete and all(lr < .064 for lr in primary.values())),
        "P3": dict(claim="Both dense arms select a rate of at least 0.008",
                   selected={k: v["lr"] for k, v in sel.get("dense", {}).items() if v},
                   holds=complete and all(lr >= .008 for lr in dense)),
    } if complete else {}
    result["checks"] = []
    return result
