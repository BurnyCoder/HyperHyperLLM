"""Model contracts, including numerical references independent of the batched paths."""
from io import BytesIO
import math

import pytest
import torch
from torch.nn import functional as F

from hyperhyperllm.model import (
    Chain, Generator, decode, decoder_sizes, normalized_mse, reconstruction_precision,
)


@pytest.fixture(scope="module", autouse=True)
def single_thread():
    """Keep these small CPU checks independent of workstation core count."""
    previous = torch.get_num_threads()
    torch.set_num_threads(1)
    yield
    torch.set_num_threads(previous)


def count(model):
    """Count only independently owned scalars, never the materialized outputs."""
    return sum(p.numel() for p in model.parameters())


@pytest.mark.parametrize("large,n3,n2,n1", [
    (False, 229696, 233792, 279040), (True, 1049728, 1053824, 1099072),
])
def test_complete_generation_and_matched_initialization(large, n3, n2, n1):
    """All matched arms start with the same decoder, even on different prompts."""
    tokens = torch.arange(24).reshape(2, 12)
    chain = Chain(seed=9, large=large)
    assert count(chain) == n1 and sum(decoder_sizes(large)) == n3
    assert count(Chain(mode="static", large=large)) == n1 - 41152
    assert count(Chain(levels=0, large=large)) == n3
    w2, w3 = chain.generate_weights(tokens)
    assert w2.shape == (2, n2) and w3.shape == (2, n3)
    assert not w2.is_leaf and not w3.is_leaf
    assert all(name.startswith(("root.", "embed.", "gru.", "condition.")) for name, _ in chain.named_parameters())
    torch.testing.assert_close(w3[0], w3[1])
    expected = chain(tokens)
    for arm in [Chain(levels=1, seed=9, large=large), Chain(levels=0, matched=True, seed=9, large=large)]:
        torch.testing.assert_close(arm(tokens), expected, atol=2e-5, rtol=2e-5)
    # This includes the GRU's deliberately zero first-step gradient, which is connected.
    loss = decode(tokens, w3, large).square().mean()
    grads = torch.autograd.grad(loss, (w2, w3, *chain.parameters()))
    assert all(g.isfinite().all() for g in grads)
    assert grads[0].norm() > 0 and grads[1].norm() > 0
    assert torch.autograd.grad(chain(tokens).square().mean(), chain.condition.weight)[0].norm() > 0


def test_decoder_against_standalone_reference():
    """Rebuild the tiny decoder from flat serialized weights using explicit attention."""
    tokens = torch.arange(12).reshape(2, 6)
    model = Chain()
    with torch.no_grad():
        model.condition.weight.fill_(0.01)
        _, flat = model.generate_weights(tokens)
        # A separate storage round trip guards against dependencies on the generator.
        storage = BytesIO()
        torch.save(flat, storage)
        storage.seek(0)
        rows = torch.load(storage, weights_only=True)
        actual = model(tokens)
    for row, text, logits in zip(rows, tokens, actual, strict=True):
        pieces = iter(row.split(decoder_sizes()))
        x = F.embedding(text, next(pieces).view(1024, 64))
        phase = torch.outer(torch.arange(6), 10000 ** (-torch.arange(8) / 8))
        rotation = torch.polar(torch.ones_like(phase), phase)

        def rotate(heads):
            """Multiply complex pairs to check RoPE independently of real arithmetic."""
            z = torch.view_as_complex(heads.reshape(4, 6, 8, 2))
            return torch.view_as_real(z * rotation).flatten(-2)

        for _ in range(2):
            h = F.rms_norm(x, (64,), next(pieces), eps=1e-5)
            q, k, v = [F.linear(h, next(pieces).view(64, 64)).view(6, 4, 16).transpose(0, 1)
                       for _ in range(3)]
            scores = rotate(q) @ rotate(k).mT / 4
            scores.masked_fill_(torch.ones(6, 6, dtype=torch.bool).triu(1), -torch.inf)
            attended = (scores.softmax(-1) @ v).transpose(0, 1).reshape(6, 64)
            x = x + F.linear(attended, next(pieces).view(64, 64))
            h = F.rms_norm(x, (64,), next(pieces), eps=1e-5)
            ff = F.gelu(F.linear(h, next(pieces).view(256, 64)))
            x = x + F.linear(ff, next(pieces).view(64, 256))
        x = F.rms_norm(x, (64,), next(pieces), eps=1e-5)
        torch.testing.assert_close(F.linear(x, next(pieces).view(1024, 64)), logits, atol=2e-5, rtol=2e-5)
        assert next(pieces, None) is None
    with pytest.raises(ValueError):
        decode(tokens, flat[:, :-1])


@pytest.mark.parametrize("mode", ["static", "prompt", "token"])
def test_causal_prefix_regeneration(mode):
    """Force non-neutral conditions so a future-token leak would be visible."""
    model = Chain(mode=mode)
    text = torch.arange(72).reshape(2, 36)
    other = text.clone()
    other[:, 34:] += 30
    with torch.no_grad():
        if mode != "static":
            model.condition.weight.normal_(std=0.01)
        prefix = text[:, :34] if mode == "token" else text[:, :32]
        _, weights = model.generate_weights(prefix)
        if mode == "static":
            assert weights.shape[0] == 1
        else:
            assert not torch.equal(weights[0], weights[1])
        batched = model(text[:, :34], last=True)
        serial = []
        for i in range(len(text)):
            _, w = model.generate_weights(prefix[i:i+1])
            serial.append(decode(text[i:i+1, :34], w)[0, -1])
        torch.testing.assert_close(batched, torch.stack(serial), atol=3e-5, rtol=2e-5)
        torch.testing.assert_close(model(text)[:, 33], batched, atol=3e-5, rtol=2e-5)
        torch.testing.assert_close(model(other)[:, 33], batched, atol=3e-5, rtol=2e-5)


@pytest.mark.parametrize("kind", ["chunked", "dense"])
def test_root_gradient_finite_differences(kind):
    """Check derivatives of a target log probability through both entire generators."""
    model = Chain(generator=kind).double()
    tokens = torch.tensor([[7, 8, 9]])
    w2, w3 = model.generate_weights(tokens)
    loss = -decode(tokens, w3, last=True).log_softmax(-1)[0, 17]
    parameter = model.root.codes if kind == "chunked" else model.root.weight
    grad, grad2, grad3 = torch.autograd.grad(loss, (parameter, w2, w3))
    assert grad2.norm() > 0 and grad3.norm() > 0
    # Sample the input and output layer of the generated dense HN independently.
    sections = [(0, grad.numel())] if kind == "chunked" else [(0, 64), (64, grad.numel())]
    with torch.no_grad():
        for start, end in sections:
            j = start + grad.flatten()[start:end].abs().argmax()
            old = parameter.flatten()[j].item()
            eps = 1e-6
            values = []
            for delta in [eps, -eps]:
                parameter.flatten()[j] = old + delta
                values.append(-model(tokens, last=True).log_softmax(-1)[0, 17].item())
            parameter.flatten()[j] = old
            assert abs(grad.flatten()[j]) > 1e-7
            assert (values[0] - values[1]) / (2 * eps) == pytest.approx(
                grad.flatten()[j].item(), rel=2e-5, abs=1e-7
            )


def test_dense_single_shot():
    """No chunk embedding, cached base decoder or repeated generation call is allowed."""
    tokens = torch.arange(6).reshape(2, 3)
    model = Chain(generator="dense")
    assert count(model) == 14739968 and model.root.out_features == 1837576
    assert count(Chain(generator="dense", levels=1)) == 14741696
    assert all(not isinstance(m, Generator) for m in model.modules())
    calls = []
    hook = model.root.register_forward_hook(lambda m, args, out: calls.append(out.shape))
    with torch.no_grad():
        w2, w3 = model.generate_weights(tokens)
        hook.remove()
        assert calls == [(2, 1837576)] and w2.shape == calls[0]
        assert w3.shape == (2, 229696)
        for segment in [slice(None, 8), slice(8, None)]:
            altered = w2.clone()
            altered[:, segment] = 0
            assert not torch.equal(model.from_w2(altered), w3)
        split = torch.cat([model.generate_weights(t[None])[1] for t in tokens])
        torch.testing.assert_close(split, w3, rtol=1e-5, atol=1e-6)
        torch.testing.assert_close(model(tokens), decode(tokens, w3))


@pytest.mark.parametrize("hidden,chunk", [(64, 32), (128, 32), (64, 64)])
def test_staged_chain_and_roundtrip(hidden, chunk):
    """Functional reconstruction uses every parameter in its original tensor order."""
    base = Generator(229696, hidden, chunk)
    original = torch.nn.utils.parameters_to_vector(base.parameters()).detach().clone()
    outer = Generator(count(base), stage=3, targets=3, target_hidden=hidden, target_chunk=chunk)
    if hidden == 64 and chunk == 32:
        assert count(base) == 233792 and count(outer) == 705472
    rows = outer()
    assert rows.shape == (3, count(base))
    lengths = [x.numel() for x in base.parameters()]
    for row in [original, rows[1]]:
        params = {name: x.view_as(p) for (name, p), x in
                  zip(base.named_parameters(), row.split(lengths), strict=True)}
        torch.testing.assert_close(torch.cat([v.flatten() for v in params.values()]), row)
        w = torch.func.functional_call(base, (params, dict(base.named_buffers())), (), strict=True)
        assert w.shape == (1, 229696)
        if row is original:
            torch.testing.assert_close(base(), w)
        else:
            w.square().mean().backward()
            assert all(p.grad is None for p in base.parameters())
            assert all(p.grad is not None for p in outer.parameters())
    assert torch.equal(original, torch.nn.utils.parameters_to_vector(base.parameters()))


def test_layerwise_mse():
    """Check the variance denominator and normalization over targets and parameters."""
    target = torch.tensor([[1., 3., 1.], [1., 3., 5.]])
    pred = target + torch.tensor([1., 2., 3.])
    expected = (1 + 4 + 9 / 4) / 3
    precision = reconstruction_precision(target, [2, 1])
    assert normalized_mse(pred, target, [2, 1], precision=precision).item() == pytest.approx(expected)
    assert normalized_mse(pred, target, [2, 1]).item() == pytest.approx(expected)
    assert normalized_mse(target, target, [3]).item() == 0
    assert math.isfinite(normalized_mse(pred[:1], target[:1], [2, 1]).item())


def test_tiny_corpus_overfit():
    """A diagnostic run must learn a tiny sequence using only the root optimizer."""
    model = Chain()
    trainer = torch.optim.AdamW(model.parameters(), lr=1e-3)
    text = torch.tensor([[5, 6, 7, 8, 9, 10, 11, 12]])
    losses = []
    for _ in range(40):
        trainer.zero_grad(set_to_none=True)
        logits = model(text[:, :-1], condition=text[:, :2])
        loss = F.cross_entropy(logits[:, 1:].flatten(0, 1), text[:, 2:].flatten())
        losses.append(loss.item())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1)
        trainer.step()
    assert losses[-1] < losses[0] / 2
