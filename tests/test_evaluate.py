"""Independent checks for held-out masking, directional KL and intervention pairing."""
import math

import numpy as np
import pytest
import torch

from hyperhyperllm.evaluate import (
    _bigram, _donor, _errors, _kl, _mask, _scores, _summarize, _noise, _perturb,
)


def test_token_weighting_eos_padding_and_sidecar(tmp_path):
    """Pad is excluded, EOS is scored and the story means are not equally weighted."""
    truth = torch.tensor([[2, 0], [3, 2]])
    logits = torch.zeros(2, 2, 4)
    logits[0, 0, 2] = math.log(3)
    loss, hit = _scores(logits, truth)
    stats = _summarize(tmp_path, "early:E05.2", loss, hit, truth.ne(0))
    expected = (math.log(2) + 2 * math.log(4)) / 3
    assert stats["nll"] == pytest.approx(expected)
    assert stats["accuracy"] == pytest.approx(1/3)
    with np.load(tmp_path / "early-E05.2.npz") as raw:
        np.testing.assert_array_equal(raw["count"], [1, 2])
        np.testing.assert_allclose(raw["loss"], [math.log(2), 2 * math.log(4)])


def test_adjacent_donors_and_common_mask():
    """Only token swaps need the intersection of valid donor and receiver positions."""
    y = torch.tensor([[2, 0], [5, 2], [4, 2], [7, 2]])
    np.testing.assert_array_equal(_donor(y), y[[1, 0, 3, 2]])
    assert torch.equal(_donor(_donor(y)), y)
    assert _mask(y, "E18").sum() == 6 and _mask(y, "E11").sum() == 7


def test_kl_reference_order_and_noise():
    """A nonsymmetric Bernoulli example distinguishes the two KL directions."""
    p = torch.tensor([[[.8, .2]]])
    q = torch.tensor([[[.5, .5]]])
    assert _kl(p.log(), q.log()).item() == pytest.approx(.8 * math.log(1.6) + .2 * math.log(.4))
    x = torch.tensor([[0., 0., 3., 4.]])
    eps = _noise([2, 2], torch.device("cpu"))
    assert torch.equal(_perturb(x, eps)[:, :2], x[:, :2])
    torch.testing.assert_close(_perturb(x, eps)[:, 2:], x[:, 2:] + .01 * math.sqrt(12.5) * eps[1])
    report = _errors(x, x, [2, 2])
    assert report["mse"] == 0 and report["normalized_mse"] == 0


def test_bigram_stream():
    """Only supervised transitions enter the add-one counter."""
    train = np.full((2, 35), 4, dtype=np.int64)
    train[:, 32:] = [3, 2, 0]
    logp = _bigram(train)
    assert logp[4, 3].exp().item() == pytest.approx(3/1026)
    assert logp[2, 0].exp().item() == pytest.approx(1/1024)
