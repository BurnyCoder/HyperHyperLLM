"""Reproduce reports from isolated archives, without local checkpoints or a GPU."""
import numpy as np
import pytest

from hyperhyperllm import analysis
from hyperhyperllm.study import RUNS, digest, groups, lineage, manifest_digest, read, save, steps


@pytest.fixture
def archive(tmp_path, monkeypatch):
    """Make two ordered stories and every score file required by the requested run."""
    monkeypatch.setattr(analysis, "RESULTS", tmp_path)
    data = {"tokenizer": {"sha256": "a" * 64},
            "splits": {"test": {"sha256": "b" * 64, "story_ids_sha256": "c" * 64, "stories": 2}}}
    save(tmp_path / "data.json", data)

    def write(rid, counts=(2, 2)):
        r = RUNS[rid]
        folder = tmp_path / rid
        train = {"id": rid, "config": r, "manifest": manifest_digest(data),
                 "updates": steps(r), "sha256": "d" * 64}
        save(folder / "train.json", train)
        scores = {}
        for label in groups(r):
            if label.startswith(("E20.", "E24.")):
                continue
            path = folder / (label.replace(":", "-") + ".npz")
            fields = {"count": counts, "loss": [1., 3.], "correct": [1, 0]}
            if label.startswith("E18."):
                fields.update(count=[min(counts)] * 2, reference_loss=fields["loss"])
            np.savez(path, **fields)
            scores[path.name] = digest(path)
        save(folder / "eval.json", {"id": rid, "lineage": lineage(data, train, r), "scores": scores})
        return folder

    return write


def test_staged_preservation_waits_for_every_original(archive):
    """The staged CLI may evaluate 18 before evaluating any of its direct sources."""
    for rid in ("18", "02", "06"):
        archive(rid)
        assert analysis.analyze()[2] == {}
    folder = archive("10")
    preservation = analysis.analyze()[2]
    assert preservation["verdict"] == "preserved"
    assert all(preservation[rid]["delta"] == 0 for rid in ("02", "06", "10"))
    (folder / "E02.0.npz").unlink()
    assert analysis.analyze()[2] == {}


@pytest.mark.parametrize("change", ["order", "checkpoint", "budget", "config", "lineage", "scores"])
def test_reject_stale_records(archive, change):
    """No successful contrast is allowed after a change to any bound input."""
    archive("01")
    folder = archive("04")
    assert analysis.analyze()[0][0]["verdict"] == "preliminary"
    if change == "order":
        path = folder.parent / "data.json"
        data = read(path)
        data["splits"]["test"]["story_ids_sha256"] = "e" * 64
        save(path, data)
    elif change in ("lineage", "scores"):
        path = folder / "eval.json"
        ev = read(path)
        ev.pop(change)
        save(path, ev)
    else:
        path = folder / "train.json"
        train = read(path)
        if change == "checkpoint":
            train["sha256"] = "f" * 64
        elif change == "budget":
            train["updates"] //= 2
        else:
            train["config"]["seed"] += 1
        save(path, train)
    with pytest.raises(ValueError):
        analysis.analyze()


def test_reordered_losses_without_count_change(archive):
    """Token counts and overall NLL match, but the paired bootstrap would be wrong."""
    archive("01")
    path = archive("04") / "E09.0.npz"
    np.savez(path, count=[2, 2], loss=[3., 1.], correct=[0, 1])
    with pytest.raises(ValueError, match="E09.0.npz"):
        analysis.analyze()


def test_joint_schedule_requires_identical_counts(archive):
    """Each within-schedule pair matches. The cross-schedule mean still needs a check."""
    for rid in ("01", "04", "52", "53", "60", "61"):
        archive(rid, counts=(1, 2) if rid in ("60", "61") else (2, 2))
    with pytest.raises(ValueError, match="population"):
        analysis.analyze()
