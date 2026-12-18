"""Descriptive post hoc code-assignment contrasts from archived story scores."""
import numpy as np

from . import analysis
from .study import RUNS, read

DIRECT = ("02", "06", "10")
INNER = (("15", "16", "17"), ("74", "75", "76"), ("77", "78", "79"))
OUTER = ("18", "80", "81")


def _records(data):
    """Validate ordered parents and checkpoint ancestry before using either grid."""
    ready = {}
    for col, rid in enumerate(DIRECT):
        r = RUNS[rid]
        if r["mode"] != "direct" or r["seed"] != col:
            raise ValueError(f"{rid} direct target order differs from the code seeds")
        if analysis._verified(r, data):
            ready[rid] = read(analysis.RESULTS / rid / "train.json")["sha256"]

    def check(rid, parents, level, seed=0, roll=0):
        """A missing source leaves its descendants pending. A changed one is an error."""
        if rid not in RUNS:
            return
        r = RUNS[rid]
        if (r["mode"] != "staged" or r["levels"] != level or r["seed"] != 0
                or tuple(r["parents"]) != parents or r.get("code_seed", 0) != seed
                or r.get("code_roll", 0) != roll):
            raise ValueError(f"Unexpected code assignment or parent order for {rid}")
        if not analysis._verified(r, data) or not all(p in ready for p in parents):
            return
        train = read(analysis.RESULTS / rid / "train.json")
        if train.get("parents") != {p: ready[p] for p in parents}:
            raise ValueError(f"{rid} parent checkpoint hashes do not match")
        ready[rid] = train["sha256"]

    for seed, row in enumerate(INNER):
        for rid, target in zip(row, DIRECT, strict=True):
            check(rid, (target,), 1, seed=seed)
    for roll, rid in enumerate(OUTER):
        check(rid, INNER[0], 2, roll=roll)
    return ready


def _grid(runs, targets, scores, count):
    """Rows are interventions, columns are fixed targets, final axis is story."""
    loss = np.asarray(scores)
    # A positive roll i places original block zero at target i. Thus the designated
    # cells are diagonal in both grids, for different experimental reasons.
    margins = np.stack([
        loss[i, i] - np.delete(loss[:, i], i, axis=0).mean(axis=0)
        for i in range(len(targets))
    ])
    # Average within each story first to retain the covariance between target IDs.
    effect = analysis.paired(margins.mean(axis=0), count)
    return dict(**effect, targets=list(targets), runs=[list(row) for row in runs],
                stories=len(count), tokens=int(count.sum()),
                nll_grid=(loss.sum(axis=-1) / count.sum()).tolist(),
                per_target={t: analysis.paired(d, count)
                            for t, d in zip(targets, margins, strict=True)})


def analyze():
    """Each grid reports an effect only when all nine cells and their sources verify."""
    result = {"inner": {}, "outer": {}}
    data = read(analysis.RESULTS / "data.json")
    ready = _records(data)
    if not all(t in ready for t in DIRECT):
        return result
    with np.load(analysis.endpoint(DIRECT[0])) as source:
        count = source["count"]
    test = data["splits"]["test"]
    if (count.ndim != 1 or len(count) != test.get("stories", len(count))
            or count.sum() != test.get("targets", count.sum()) or np.any(count <= 0)):
        raise ValueError("Invalid story counts for the crossover")

    def scores(rid, label=None):
        """Require the same number of valid targets on every individual story."""
        with np.load(analysis.endpoint(rid, label)) as raw:
            if not np.array_equal(count, raw["count"]):
                raise ValueError(f"Different per-story counts for {rid} {label}")
            loss = raw["loss"].astype(float)
            if loss.shape != count.shape or not np.isfinite(loss).all():
                raise ValueError(f"Invalid losses for {rid} {label}")
            return loss

    for rid in DIRECT[1:]:
        scores(rid)
    if all(rid in ready for row in INNER for rid in row):
        cells = [[scores(rid, "E05.0") for rid in row] for row in INNER]
        result["inner"] = _grid(INNER, DIRECT, cells, count)
    if all(rid in ready for rid in OUTER):
        for rid in INNER[0]:
            scores(rid, "E05.0")
        cells = [[scores(rid, f"E06.{j}") for j in range(3)] for rid in OUTER]
        result["outer"] = _grid([(rid,) * 3 for rid in OUTER], INNER[0], cells, count)
    return result


def markdown(result):
    """Render a summary under reports/ with direct links to the score archives."""
    lines = ["## Code assignment crossover · descriptive post hoc analysis", "",
             "Cells show held-out negative log likelihood (NLL) in nats per target token. "
             "For each target, subtract the mean of the other two rows from the bold cell. "
             "Negative differences favor the designated assignment. The overall difference "
             "weights the three targets equally. Paired 95% story bootstrap intervals ([paired resampling as in Koehn 2004](https://aclanthology.org/W04-3250/)) are "
             "unadjusted and conditional on these fitted models."]
    for kind, title, explanation in [
        ("inner", "Inner generator", "The code seed matches the direct model seed on the diagonal. "
         "Initial projection weights stay fixed across rows."),
        ("outer", "Outer generator", "Roll +i gives target i the original first block of codes. "
         "All three inner generators shared an initialization, so this is a block assignment "
         "contrast without a unique seed match. Target order stays fixed."),
    ]:
        grid = result[kind]
        lines += ["", f"### {title}", "", explanation, ""]
        if not grid:
            lines.append("Pending complete paired evidence.")
            continue
        def interval(row):
            return f"{row['delta']:+.6f} [{row['low']:+.6f}, {row['high']:+.6f}]"

        targets = grid["targets"]
        lines += [f"Mean difference [95% interval] **{interval(grid)}**.", "",
                  "|Assignment|" + "|".join(f"Target {t}" for t in targets) + "|",
                  "|---|---:|---:|---:|"]
        for i, row in enumerate(grid["nll_grid"]):
            cells = [f"Seed {i}" if kind == "inner" else f"Roll +{i}"]
            for j, value in enumerate(row):
                rid = grid["runs"][i][j]
                label = "E05.0" if kind == "inner" else f"E06.{j}"
                link = f"[{value:.6f}](../results/{rid}/{label}.npz)"
                cells.append(f"**{link}**" if i == j else link)
            lines.append("|" + "|".join(cells) + "|")
        lines.append("|Difference [95% interval]|" +
                     "|".join(interval(grid["per_target"][t]) for t in targets) + "|")
    return "\n".join(lines) + "\n"
