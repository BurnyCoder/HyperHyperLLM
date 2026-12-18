"""Entire generated networks with gradients all the way to the outermost generator.

The only stored trainable module is the root of a particular experiment: the outermost
generator plus, for prompt and token arms, its prompt encoder (embed, gru, condition). Flat vectors
are the interchange format for interventions, reconstruction targets and standalone
decoding. Templates on the meta device specify names without allocating base weights.
"""
import math
import threading
from functools import lru_cache

import torch
from torch import Tensor, nn
from torch.nn import functional as F

VOCAB, CONTEXT, HEADS = 1024, 128, 4
CODE = 32
CODE_STD = 1 / 8


@lru_cache
def decoder_layout(large: bool = False) -> dict[str, tuple[int, ...]]:
    """Canonical flat ordering, also used to group reconstruction errors and noise."""
    width, blocks = (128, 4) if large else (64, 2)
    layout = {"embedding": (VOCAB, width)}
    for i in range(blocks):
        layout[f"attn_norm{i}"] = (width,)
        for projection in ("query", "key", "value", "out"):
            layout[f"{projection}{i}"] = (width, width)
        layout[f"ff_norm{i}"] = (width,)
        layout[f"expand{i}"] = (width * 4, width)
        layout[f"reduce{i}"] = (width, width * 4)
    layout["norm"] = (width,)
    layout["vocab"] = (VOCAB, width)  # Deliberately untied.
    return layout


def decoder_sizes(large: bool = False) -> list[int]:
    """Scalar counts in the shared checkpoint and functional-call order."""
    return [math.prod(shape) for shape in decoder_layout(large).values()]


def _decoder_stats(large: bool) -> tuple[Tensor, Tensor]:
    """Fixed affine calibration on emission, never applied a second time at decode.

    Adapt fan-in targets from https://arxiv.org/pdf/2312.08399 section 4.1 ("Hyperfan-in"). The
    idea of matching target statistics comes from https://arxiv.org/pdf/2604.02215
    appendix B.6 ("Initialization target statistics", per-level matching in Alg. 3);
    the 1/sqrt(fan_in) scales used here are our adaptation, not that paper's values.
    """
    means, scales = [], []
    for name, shape in decoder_layout(large).items():
        # Unit-centered gains and scaled residual outputs keep both paths active.
        gain = len(shape) == 1
        scale = 0.02 if gain else shape[-1] ** -0.5
        if name.startswith(("out", "reduce")):
            scale /= math.sqrt(2 * (4 if large else 2))
        means.append(torch.full((math.prod(shape),), float(gain)))
        scales.append(torch.full((math.prod(shape),), scale))
    return torch.cat(means), torch.cat(scales)


def _generator_stats(size: int, hidden: int, chunk: int) -> tuple[Tensor, Tensor]:
    """Calibrate all three groups of a generated HN, including its embeddings."""
    n_codes = size - hidden * (CODE + chunk)
    if n_codes <= 0 or n_codes % CODE:
        raise ValueError("Generator size is incompatible with its target architecture")
    scales = torch.cat([
        torch.full((n_codes,), CODE_STD),
        torch.full((hidden * CODE,), CODE ** -0.5),
        torch.full((chunk * hidden,), (hidden // 2) ** -0.5),
    ])
    return torch.zeros_like(scales), scales


def _affine(module: nn.Module, stats: tuple[Tensor, Tensor]) -> None:
    """Recreate fixed constants from architecture on load, keeping exports compact."""
    module.register_buffer("center", stats[0], persistent=False)
    module.register_buffer("scale", stats[1], persistent=False)


def _chunks(codes: Tensor, first: Tensor, second: Tensor, condition: Tensor | None) -> Tensor:
    """Shared MLP for explicit target IDs, generated HNs and prompt-conditioned roots.

    Each row of the code table identifies one chunk. No Python loop over chunks.
    See https://hypnettorch.readthedocs.io/en/latest/hnets.html#chunked-mlp-hypernetwork.
    """
    hidden = (codes / CODE_STD) @ first.mT
    if condition is not None:
        # Add only after the shared first projection to avoid repeating that multiply.
        hidden = hidden + condition[:, None, :]
    return (F.silu(hidden) @ second.mT).flatten(1)


class Generator(nn.Module):
    """Chunked HN (stage 2) or HHN (stage 3), one complete row per target ID."""

    def __init__(self, size: int, hidden: int = 64, chunk: int = 32, targets: int = 1,
                 stage: int = 2, target_hidden: int = 64, target_chunk: int = 32):
        """Allocate ID-specific embeddings and one shared pair of nonlinear projections."""
        super().__init__()
        if hidden not in (64, 128) or chunk not in (32, 64) or targets < 1:
            raise ValueError("Unsupported hidden width, chunk size or target count")
        if stage == 2 and size in (sum(decoder_sizes()), sum(decoder_sizes(True))):
            _affine(self, _decoder_stats(size == sum(decoder_sizes(True))))
        elif stage == 3:
            _affine(self, _generator_stats(size, target_hidden, target_chunk))
        else:
            raise ValueError("Expected a complete decoder (stage 2) or HN (stage 3)")

        self.size = size
        self.codes = nn.Parameter(torch.randn(targets, math.ceil(size / chunk), CODE) * CODE_STD)
        # SiLU(u) - SiLU(-u) = u. Paired orthogonal matrices therefore transport
        # unit variance at initialization, then both halves optimize independently.
        # Wider ablations use independent rotations for each 32-row block.
        def rotation():
            return nn.init.orthogonal_(torch.empty(CODE, CODE))

        copies = hidden // (2 * CODE)
        q = torch.cat([rotation() for _ in range(copies)])
        r = torch.cat([
            torch.cat([rotation() for _ in range(copies)], dim=1)
            for _ in range(chunk // CODE)
        ]) / math.sqrt(copies)
        self.first = nn.Parameter(torch.cat((q, -q)))
        self.second = nn.Parameter(torch.cat((r, -r), dim=1))

    def forward(self, condition: Tensor | None = None) -> Tensor:
        """Return physical downstream weights, cropping any padding after the final chunk."""
        raw = _chunks(self.codes, self.first, self.second, condition)
        return torch.addcmul(self.center, self.scale, raw[:, :self.size])


def reconstruction_precision(target: Tensor, sizes: list[int]) -> Tensor:
    """Inverse population variance of each tensor pooled over all training IDs.

    Cache this once per frozen set. Adapted from https://arxiv.org/pdf/2209.14733 eq. 2.
    """
    groups = target.split(sizes, dim=-1)
    return torch.cat([(g.var(correction=0) + 1e-8).reciprocal().expand(size)
                      for g, size in zip(groups, sizes, strict=True)])


def normalized_mse(pred: Tensor, target: Tensor, sizes: list[int],
                   precision: Tensor | None = None) -> Tensor:
    """Normalize group errors and average over all scalars and all target identities."""
    if pred.shape != target.shape or sum(sizes) != target.shape[-1]:
        raise ValueError("Mismatched reconstruction shapes")
    if precision is None:
        precision = reconstruction_precision(target, sizes)
    return ((pred - target).square() * precision).mean()


def _linear(x: Tensor, weight: Tensor) -> Tensor:
    """Broadcast one shared decoder or use one generated matrix per story."""
    if weight.shape[0] == 1:
        return F.linear(x, weight[0])
    return torch.bmm(x, weight.mT)


@lru_cache
def _phase(dim: int, device: torch.device, dtype: torch.dtype) -> tuple[Tensor, Tensor]:
    """Position-only constants, independent of weights and text. Never cache K or V."""
    # First call may be an inference pass. Later gradients must be able to save
    # these tensors for backward, so avoid caching inference-only tensors.
    with torch.inference_mode(False):
        rate = 10000 ** (-torch.arange(0, dim, 2, device=device, dtype=dtype) / dim)
        phase = torch.outer(torch.arange(CONTEXT, device=device, dtype=dtype), rate)
        return phase.cos(), phase.sin()


def _rotate(heads: Tensor) -> Tensor:
    """Apply RoPE to adjacent channel pairs, following https://arxiv.org/abs/2104.09864."""
    length = heads.shape[-2]
    dtype = torch.float64 if heads.dtype == torch.float64 else torch.float32
    cos, sin = _phase(heads.shape[-1], heads.device, dtype)
    c, s = cos[:length], sin[:length]
    x, y = heads[..., 0::2], heads[..., 1::2]
    return torch.stack((x * c - y * s, x * s + y * c), dim=-1).flatten(-2).to(heads.dtype)


class _Decoder(nn.Module):
    """Meta-device signature for strict functional execution of a generated Transformer."""

    def __init__(self, large: bool):
        """Meta parameters are shape declarations only and never belong to an optimizer."""
        super().__init__()
        self.blocks = 4 if large else 2
        self.layout = decoder_layout(large)
        for name, shape in self.layout.items():
            self.register_parameter(name, nn.Parameter(torch.empty(shape, device="meta")))

    def forward(self, tokens: Tensor, last: bool) -> Tensor:
        """Pre-RMSNorm causal attention followed by a two-matrix GELU feed-forward."""
        batch, length = tokens.shape
        if self.embedding.shape[0] == 1:
            x = F.embedding(tokens, self.embedding[0])
        else:
            story = torch.arange(batch, device=tokens.device)[:, None]
            x = self.embedding[story, tokens]
        width = x.shape[-1]
        for i in range(self.blocks):
            # RMS statistics live in the residual stream precision, gains vary by story.
            h = F.rms_norm(x, (width,), eps=1e-5) * getattr(self, f"attn_norm{i}")[:, None]
            q, k, v = [
                _linear(h, getattr(self, f"{name}{i}")).view(batch, length, HEADS, -1).transpose(1, 2)
                for name in ("query", "key", "value")
            ]
            # https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html
            context = F.scaled_dot_product_attention(_rotate(q), _rotate(k), v, is_causal=True)
            x = x + _linear(context.transpose(1, 2).reshape(batch, length, width), getattr(self, f"out{i}"))
            h = F.rms_norm(x, (width,), eps=1e-5) * getattr(self, f"ff_norm{i}")[:, None]
            ff = F.gelu(_linear(h, getattr(self, f"expand{i}")))
            x = x + _linear(ff, getattr(self, f"reduce{i}"))
        if last:
            x = x[:, -1:]  # Avoid the full vocabulary projection for forced prefixes.
        logits = _linear(F.rms_norm(x, (width,), eps=1e-5) * self.norm[:, None], self.vocab)
        return logits[:, 0] if last else logits


class _Inner(nn.Module):
    """Signature for the generated HN. Every input table entry is itself generated."""

    def __init__(self, large: bool):
        """The generated HN is always the specified 32→64→32 architecture."""
        super().__init__()
        self.layout = {"codes": (sum(decoder_sizes(large)) // CODE, CODE),
                       "first": (64, CODE), "second": (CODE, 64)}
        for name, shape in self.layout.items():
            self.register_parameter(name, nn.Parameter(torch.empty(shape, device="meta")))

    def forward(self) -> Tensor:
        """Receive all context indirectly through the generated tensors."""
        return _chunks(self.codes, self.first, self.second, None)


# functional_call temporarily swaps tensor bindings. Never share them between threads.
_templates = threading.local()


def _apply(kind, large: bool, flat: Tensor, *args) -> Tensor:
    """Bind exactly one differentiable slice to each named tensor, rejecting extra scalars."""
    key = f"{kind.__name__}_{large}"
    template = getattr(_templates, key, None)
    if template is None:
        template = kind(large)
        setattr(_templates, key, template)
    sizes = [math.prod(shape) for shape in template.layout.values()]
    if flat.ndim != 2 or flat.shape[-1] != sum(sizes):
        raise ValueError(f"{kind.__name__} requires [models, {sum(sizes)}] physical weights")
    params = {name: part.view(len(flat), *shape) for (name, shape), part in
              zip(template.layout.items(), flat.split(sizes, dim=1), strict=True)}
    # https://docs.pytorch.org/docs/stable/generated/torch.func.functional_call.html
    return torch.func.functional_call(template, params, args, strict=True)


def decode(tokens: Tensor, w3: Tensor, large: bool = False, last: bool = False) -> Tensor:
    """Run a standalone decoder. Accept FP64 for finite differences, otherwise return FP32."""
    if tokens.ndim != 2 or not 1 <= tokens.size(1) <= CONTEXT:
        raise ValueError("Expected between 1 and 128 tokens per story")
    if w3.ndim == 1:
        w3 = w3.unsqueeze(0)
    if w3.size(0) not in (1, len(tokens)):
        raise ValueError("Expected one shared decoder or one decoder per story")
    bf16 = w3.is_cuda and w3.dtype == torch.float32 and torch.cuda.is_bf16_supported()
    with torch.autocast("cuda", dtype=torch.bfloat16, enabled=bf16):
        logits = _apply(_Decoder, large, w3, tokens, last)
    return logits.to(w3.dtype)


class Chain(nn.Module):
    """One optimized root for the direct, single-generator and two-generator arms."""

    def __init__(self, mode: str = "prompt", levels: int = 2, generator: str = "chunked",
                 large: bool = False, seed: int = 0, matched: bool = False):
        """Start all paired arms from the same deterministic seed, without consuming data RNG."""
        super().__init__()
        if mode not in ("static", "prompt", "token") or levels not in (0, 1, 2):
            raise ValueError("Unknown conditioning mode or generation depth")
        if generator not in ("chunked", "dense"):
            raise ValueError("Unknown generator architecture")
        if generator == "dense" and (mode != "prompt" or levels == 0 or large):
            raise ValueError("Dense generation is defined for small prompt-conditioned arms")
        self.mode, self.levels, self.generator, self.large = mode, levels, generator, large
        size = sum(decoder_sizes(large))
        # All parameters are created on CPU and moved together by the caller.
        with torch.random.fork_rng(devices=[]):
            torch.default_generator.manual_seed(seed)
            if levels == 0 and not matched:
                center, scale = _decoder_stats(large)
                self.direct = nn.Parameter(center + scale * torch.randn(size))
                return
            if generator == "dense":
                self._dense(size)
            else:
                self._calibrate(size)
            if levels and mode != "static":
                # Constructed last so chunked HN and HHN have identical prompt encoders.
                self.embed = nn.Embedding(VOCAB, CODE)
                self.gru = nn.GRU(CODE, CODE, batch_first=True)
                if generator == "chunked":
                    self.condition = nn.Linear(CODE, 64, bias=False)
                    nn.init.zeros_(self.condition.weight)

    @torch.no_grad()
    def _calibrate(self, size: int) -> None:
        """Perform the two-stage initialization once, before the training graph exists.

        At step zero the outer chunk MLP is the orthogonal map RQ. Apply its
        inverse to a fresh calibrated HN so the root emits that HN by construction.
        The independent HN is discarded in the two-stage arm. Only the matched
        control arms copy initial weights, never a training or inference forward.
        """
        inner = Generator(size)
        initial = nn.utils.parameters_to_vector(inner.parameters())
        outer = Generator(initial.numel(), stage=3)
        standardized = (initial / outer.scale).view(-1, CODE)
        q, r = outer.first[:CODE], outer.second[:, :CODE]
        outer.codes[0].copy_(CODE_STD * (standardized @ r @ q))
        if self.levels == 2:
            self.root = outer
            _affine(self, _decoder_stats(self.large))
            return
        # Copy into genuine independent leaves on the two matched baseline arms.
        flat = outer()[0]
        pieces = flat.split([p.numel() for p in inner.parameters()])
        for parameter, piece in zip(inner.parameters(), pieces, strict=True):
            parameter.copy_(piece.view_as(parameter))
        if self.levels == 1:
            self.root = inner
        else:
            self.direct = nn.Parameter(inner()[0].clone())

    def _dense(self, size: int) -> None:
        """One dense output per network. No chunk embeddings or coordinate inputs."""
        width = 8 if self.levels == 2 else 64
        total = width * (size + 1) if self.levels == 2 else size
        self.condition = nn.Linear(CODE, width, bias=False)
        self.root = nn.Linear(width, total, bias=False)
        nn.init.normal_(self.root.weight, std=width ** -0.5)
        if self.levels == 2:
            # Scale B for its own fan-in of eight, leaving A at unit variance.
            nn.init.normal_(self.root.weight[width:], std=1 / width)
        _affine(self, _decoder_stats(self.large))

    def from_w2(self, w2: Tensor) -> Tensor:
        """Materialize the decoder after an optional intervention on generated HN weights."""
        if self.levels != 2:
            raise ValueError("No second generator in this arm")
        if self.generator == "dense":
            # A times scalar one equals A's only column. All B rows execute in one bmm.
            a, b = w2.split((8, 8 * self.scale.numel()), dim=1)
            hidden = F.rms_norm(F.silu(a), (8,), eps=1e-5)
            raw = torch.bmm(b.view(len(b), -1, 8), hidden.unsqueeze(-1)).squeeze(-1)
        else:
            raw = _apply(_Inner, self.large, w2)
        return torch.addcmul(self.center, self.scale, raw)

    def generate_weights(self, condition: Tensor | None = None) -> tuple[Tensor | None, Tensor]:
        """Emit both vectors, retaining graph connections for gradient diagnostics."""
        if self.levels == 0:
            return None, self.direct.unsqueeze(0)
        context = None
        if self.mode != "static":
            if condition is None or condition.ndim != 2 or condition.shape[1] == 0:
                raise ValueError("Supply the visible conditioning prefix")
            _, state = self.gru(self.embed(condition))
            context = self.condition(state[0])
        if self.generator == "dense":
            hidden = F.rms_norm(F.silu(context), (context.shape[-1],), eps=1e-5)
            output = self.root(hidden)
            if self.levels == 1:
                output = torch.addcmul(self.center, self.scale, output)
        else:
            output = self.root(context)
        if self.levels == 1:
            return None, output
        return output, self.from_w2(output)

    def forward(self, tokens: Tensor, condition: Tensor | None = None, last: bool = False) -> Tensor:
        """Prompt loss starts at the last prompt position. Token mode reweights every prefix.

        Supply a separate condition only for explicit prompts or donor interventions.
        Use last=True per prefix for bounded-memory token-mode backpropagation.
        """
        if self.mode == "token" and self.levels and not last:
            source = tokens if condition is None else condition
            return torch.stack([
                self(tokens[:, :i], condition=source[:, :i], last=True)
                for i in range(1, tokens.shape[1] + 1)
            ], dim=1)
        if condition is None:
            condition = tokens if self.mode == "token" else tokens[:, :32]
        _, weights = self.generate_weights(condition)
        return decode(tokens, weights, self.large, last)
