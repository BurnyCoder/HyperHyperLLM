"""Offline tests of the exact TinyStories sampler and cross-split leakage checks."""

import hashlib
import json
from itertools import combinations

import numpy as np
import pytest

from hyperhyperllm import data


def _story(i):
    """Make deterministic, distinct stories with a varied vocabulary for BPE."""
    return " ".join(hashlib.sha256(f"{i}/{j}".encode()).hexdigest()[:9] for j in range(54))


def test_shingle_filter_matches_brute_force():
    """Integer intersection arithmetic must include the exact 0.8 boundary."""
    idx = data._Near()
    pool = [set(range(i, i + length)) for i in range(3) for length in range(4, 17)]
    for query in pool:
        # Test every pair independently, including asymmetric set sizes.
        for match in pool:
            idx = data._Near()
            idx.add(match)
            assert idx.contains(query) == (len(match & query) / len(match | query) >= 0.8)


def test_exact_and_near_duplicates():
    """Neither case changes nor a one-word change should defeat the audit."""
    text = _story(1)
    assert data._digest(text) == data._digest("  " + text.upper().replace(" ", "\t\n"))
    idx = data._Near()
    idx.add(data._shingles(text))
    assert idx.contains(data._shingles(text + " extra"))
    assert not idx.contains(data._shingles(_story(2)))


def test_small_end_to_end(tmp_path):
    """Check fitting, window collisions, matched permutations and tamper detection."""
    val = [_story(i) for i in range(8)]
    train = [_story(i) for i in range(20, 72)]
    # Force high-priority cross-split collisions without sharing the full story.
    heldout = sorted(val, key=data._digest)[0]
    tails = [heldout + " " + _story(i) for i in range(92, 113)]
    sources = train + tails + [heldout, heldout.upper(), heldout + " extra", "short"]
    public = data._build(tmp_path, sources, val, 32, 2, 4)
    assert public["tokenizer"]["vocab_size"] == 1024
    assert _story(1) not in json.dumps(public)
    assert public["excluded"]["train"]["window_exact"] > 0
    # Copy out of the mappings so Windows permits the later corruption check.
    arrays = [np.array(data.load(tmp_path, name)) for name in ("train", "dev", "test")]
    assert [a.shape for a in arrays] == [(32, 128), (2, 128), (4, 128)]
    for matrix in arrays:
        assert np.all(matrix[:, 0] == 1) and np.all(matrix[:, 32] > 0)
    for left, right in combinations(arrays, 2):
        assert set(map(tuple, left)).isdisjoint(map(tuple, right))
    assert np.array_equal(data.load(tmp_path, "train", 0), arrays[0])
    other = data.load(tmp_path, "train", 2)
    assert not np.array_equal(other, arrays[0])
    assert set(map(tuple, other)) == set(map(tuple, arrays[0]))
    assert np.array_equal(data.load(tmp_path, "test", 2), arrays[2])
    # Reversing input order must leave commitments and learned vocabulary unchanged.
    replay = data._build(tmp_path / "again", sources[::-1], val[::-1], 32, 2, 4)
    assert public["splits"] == replay["splits"]
    assert public["tokenizer"] == replay["tokenizer"]
    text = "ß 📚\n<pad> today."
    ids = data.encode(tmp_path, text)
    assert ids[0] == 1 and min(ids[1:]) > 2
    assert data.decode(tmp_path, ids + [2, 0]) == text
    with pytest.raises(ValueError):
        data.load(tmp_path, "validation")
    (tmp_path / "dev.npy").write_bytes(b"corrupt")
    with pytest.raises(ValueError, match="SHA-256"):
        data.load(tmp_path, "dev")


def test_window_padding_and_truncation():
    """EOS must mark genuine endings, never an artificial context cutoff."""
    short = data._window([3] * 32)
    assert short == [1] + [3] * 32 + [2] + [0] * 94
    assert data._window([3] * 190) == [1] + [3] * 127


def test_underfilled_split_fails_closed(tmp_path):
    """There is no fallback to sampling with replacement or training on validation."""
    with pytest.raises(ValueError, match="eligible"):
        data._build(tmp_path, [_story(1)] * 8, [_story(2)] * 8, 3, 1, 1)
    assert not (tmp_path / "manifest.json").exists()
