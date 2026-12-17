"""Reproduce the two tables in reports/reviews/06-staged-ablations.md without inference."""
import numpy as np

from hyperhyperllm.analysis import _verified, contrast, endpoint, paired
from hyperhyperllm.study import RESULTS, RUNS, read

TARGETS = ("02", "06", "10")
VARIANTS = ("Raw MSE", "Add cosine", "Width 128", "Chunk 64")
REFERENCE = "18"


def panel(rid, data):
    """Match each score to the original decoder via the ordered parent graph."""
    run = RUNS[rid]
    if not _verified(run, data):
        raise ValueError(f"Missing evidence for {rid}")
    train = read(RESULTS / rid / "train.json")
    ev = read(RESULTS / rid / "eval.json")
    cells = {}
    for j, parent in enumerate(run["parents"]):
        source = read(RESULTS / parent / "train.json")
        key = f"E06.{j}" if run["levels"] == 2 else "E05.0"
        original = parent if parent in TARGETS else RUNS[parent]["parents"][0]
        cell = ev["endpoints"][key]
        if (train["parents"][parent] != source["sha256"] or original in cells
                or cell["target_id"] != parent or cell["original_id"] != original):
            raise ValueError(f"Wrong reference for {rid}/{key}")
        with np.load(endpoint(rid, key)) as scores:
            nll = scores["loss"].sum(dtype=float) / scores["count"].sum()
        if abs(nll - cell["nll"]) > 1e-10:
            raise ValueError(f"Unexpected score for {rid}/{key}")
        cells[original] = nll
    return train["params"], cells


def difference(rid):
    """Only compare complete panels whose three original IDs occur in reference order."""
    pairs = [contrast(endpoint(rid, f"E06.{j}"), endpoint(REFERENCE, f"E06.{j}"))
             for j in range(len(TARGETS))]
    count = pairs[0][1]
    if any(not np.array_equal(n, count) for _, n in pairs):
        raise ValueError(f"Different populations in {rid}")
    ci = paired(np.mean([x for x, _ in pairs], axis=0), count)
    return f"{ci['delta']:+.4f} [{ci['low']:+.4f}, {ci['high']:+.4f}]"


def link(rid):
    return f"[{rid}](../../results/{rid}/eval.json)"


def tables():
    """Yield the rows in publication order, keeping excluded decoders explicit."""
    data = read(RESULTS / "data.json")
    for first, name in zip((15, 19, 24, 29, 34), ("Reference", *VARIANTS), strict=True):
        values = []
        for j, original in enumerate(TARGETS):
            rid = str(first + j)
            size, cells = panel(rid, data)
            values.append(f"{link(rid)} · {cells[original]:.4f}")
        yield f"|{name}|{size}|" + "|".join(values) + "|"

    yield ""
    labels = {"18": "Reference"}
    for first, variant in zip((22, 27, 32, 37), VARIANTS, strict=True):
        labels[str(first)] = variant + " inside"
        labels[str(first + 1)] = variant + " outside"
    for j, name in enumerate(("A only", "B only", "C only", "A and B", "A and C", "B and C")):
        labels[str(39 + j)] = name
    for rid, name in labels.items():
        size, cells = panel(rid, data)
        values = "|".join(f"{cells[k]:.4f}" if k in cells else "—" for k in TARGETS)
        mean = np.mean(list(cells.values()))
        if len(cells) == len(TARGETS) and tuple(cells) != TARGETS:
            raise ValueError(f"Unexpected order in {rid}")
        interval = difference(rid) if len(cells) == len(TARGETS) and rid != REFERENCE else "—"
        yield f"|{link(rid)} · {name}|{size:,}|{values}|{mean:.4f}|{interval}|"


if __name__ == "__main__":
    print("\n".join(tables()))
