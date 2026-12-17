"""Synthetic, intentionally unbalanced stories for the post hoc code-assignment checks."""
import json

import numpy as np
import pytest

from hyperhyperllm import analysis, crossover
from hyperhyperllm.study import RUNS, digest, groups, lineage, manifest_digest, read, save, steps


@pytest.fixture
def archive(tmp_path, monkeypatch):
    """Write all required records. The two stories contain one and three targets."""
    monkeypatch.setattr(analysis, "RESULTS", tmp_path)
    data = {"tokenizer": {"sha256": "a" * 64},
            "splits": {"test": {"stories": 2, "targets": 4,
                                "sha256": "b" * 64, "story_ids_sha256": "c" * 64}}}
    save(tmp_path / "data.json", data)
    direct = ["02", "06", "10"]
    inner = ["15", "16", "17", "74", "75", "76", "77", "78", "79"]
    outer = ["18", "80", "81"]
    counts = np.array([1, 3])
    for rid in direct + inner + outer:
        folder = tmp_path / rid
        r = RUNS[rid]
        parents = {p: read(tmp_path / p / "train.json")["sha256"] for p in r.get("parents", [])}
        train = dict(id=rid, config=r, updates=steps(r), parents=parents,
                     manifest=manifest_digest(data), sha256=rid * 32)
        save(folder / "train.json", train)
        scores = {}
        for label in groups(r):
            if label.startswith("E20."):
                continue
            # Column offsets make transposing the grid observable in per-target effects.
            loss = 10 * counts
            if label.startswith("E05."):
                row, col = divmod(inner.index(rid), 3)
                loss = (2 + col) * counts
                if row == col:
                    loss += [-1, -3 + 3 * col]
            if label.startswith("E06."):
                row, col = outer.index(rid), int(label[-1])
                loss = (2 + col) * counts
                if row == col:
                    loss += [0, 3 + 3 * col]
            path = folder / (label + ".npz")
            np.savez(path, count=counts, loss=loss)
            scores[path.name] = digest(path)
        save(folder / "eval.json", dict(id=rid, lineage=lineage(data, train, r), scores=scores))
    return tmp_path


def test_paired_grid_signed_and_token_weighted(archive):
    """Resampling both stories twice gives exact percentile endpoints in this example."""
    result = crossover.analyze()
    inner, outer = result["inner"], result["outer"]
    assert inner["nll_grid"] == [[1, 3, 4], [2, 2.75, 4], [2, 3, 4.5]]
    assert outer["nll_grid"] == [[2.75, 3, 4], [2, 4.50, 4], [2, 3, 6.25]]
    assert [inner["per_target"][t]["delta"] for t in ("02", "06", "10")] == [-1, -.25, .5]
    assert [outer["per_target"][t]["delta"] for t in ("15", "16", "17")] == [.75, 1.5, 2.25]
    assert [inner[k] for k in ("delta", "low", "high")] == [-.25, -1, 0]
    assert [outer[k] for k in ("delta", "low", "high")] == [1.5, 0, 2]
    assert json.loads(json.dumps(result, allow_nan=False)) == result
    text = crossover.markdown(result).lower()
    assert "post hoc" in text and "first block" in text and "pending" not in text


@pytest.mark.parametrize("rid, pending", [("79", ["inner"]), ("81", ["outer"]), ("16", ["inner", "outer"])])
def test_no_partial_grid(archive, rid, pending):
    """The two effects need different records, but share the original three HNs."""
    (archive / rid / "eval.json").unlink()
    result = crossover.analyze()
    assert [key for key, value in result.items() if not value] == pending
    assert "pending" in crossover.markdown(result).lower()


@pytest.mark.parametrize("rid", ["78", "80", "15"])
def test_wrong_parent(archive, rid):
    path = archive / rid / "train.json"
    train = read(path)
    train["parents"][next(iter(train["parents"]))] = "f" * 64
    save(path, train)
    with pytest.raises(ValueError, match="parent"):
        crossover.analyze()


def test_story_counts_even_when_totals_match(archive):
    path = archive / "80" / "E06.1.npz"
    np.savez(path, count=[3, 1], loss=[2., 4.])
    with pytest.raises(ValueError, match="SHA-256"):
        crossover.analyze()
    ev = read(path.parent / "eval.json")
    ev["scores"][path.name] = digest(path)
    save(path.parent / "eval.json", ev)
    with pytest.raises(ValueError, match="count"):
        crossover.analyze()
