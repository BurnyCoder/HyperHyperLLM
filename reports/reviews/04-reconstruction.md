# Staged reconstruction · Runs 15–18

17 December 2026 · [Preregistration](../preregistration.md) · [Design](../../design.json) · [Paired analysis](../../results/analysis.json)

**The preservation hypothesis is contradicted.** All three lower confidence bounds exceed the registered +5% limit. One such failure would suffice. These are held-out stories for three known checkpoints. The experiment cannot establish transfer to unseen weights.

## Where did prediction quality change?

Perplexity (PPL) is the exponential of mean negative log likelihood (NLL). The final two columns give successive NLL increases in nats per target token. The links point to per-story scores. Stage 2 fits separate hypernetworks and stage 3 fits the shared outer generator.

| Target | Original PPL | Stage 2 PPL | Stage 3 PPL | Final vs original PPL change [95% interval] | Δ NLL at stage 2 | Δ NLL at stage 3 |
|---|---:|---:|---:|---:|---:|---:|
| A | [02](../../results/02/E02.0.npz) · 18.646 | [15](../../results/15/E05.0.npz) · 18.652 | [E06.0](../../results/18/E06.0.npz) · 21.271 | +14.078% [+13.803%, +14.350%] | +0.00030 | +0.13141 |
| B | [06](../../results/06/E02.0.npz) · 18.497 | [16](../../results/16/E05.0.npz) · 19.467 | [E06.1](../../results/18/E06.1.npz) · 98.700 | +433.590% [+427.321%, +439.822%] | +0.05109 | +1.62337 |
| C | [10](../../results/10/E02.0.npz) · 18.311 | [17](../../results/17/E05.0.npz) · 19.290 | [E06.2](../../results/18/E06.2.npz) · 49.168 | +168.515% [+166.537%, +170.509%] | +0.05207 | +0.93567 |

The first reconstruction alone raised PPL by 0.030% on A, 5.242% on B and 5.345% on C. The larger loss increase occurred when reconstructing the hypernetworks for all three targets. Only the final comparison has a registered preservation threshold.

## Does reconstruction retain identity?

Arrows compare stage 2 with [stage 3](../../results/18/eval.json). Normalized mean squared error (MSE) measures decoder weight error relative to each tensor’s original variance. KL is the divergence from each original next-token distribution to the reconstruction. The smallest KL against the two other originals gives the closest incorrect identity. Agreement counts matching top predictions with the intended original.

| Target | Decoder normalized MSE | Intended KL | Minimum incorrect KL | Agreement |
|---|---:|---:|---:|---:|
| [A](../../results/15/eval.json) | 1.96e-05 → 0.01079 | 0.00040 → 0.12218 | 0.41467 → 0.49349 | 98.38% → 73.43% |
| [B](../../results/16/eval.json) | 0.004525 → 0.1262 | 0.04860 → 1.59907 | 0.44448 → 1.75055 | 82.35% → 24.25% |
| [C](../../results/17/eval.json) | 0.00433 → 0.07257 | 0.04706 → 0.93774 | 0.44518 → 1.18057 | 82.83% → 34.53% |

The intended original had the smallest KL in every row at both stages, even though final prediction agreement fell to 24.25% on B. Run 18’s mean normalized error of 0.002437 was measured on the frozen hypernetworks. The larger decoder errors above measure a different set of tensors with different denominators. A small training objective provided little assurance of accurate predictions.

## Initialization and scope

**Post hoc diagnostic.** All three hypernetworks shared identical step-zero tensors. Applying the [direct decoder’s initialization](../../src/hyperhyperllm/model.py) to the shared initial chunk codes as `center + scale × (8 × codes)` in FP32 reproduced all 229,696 step-zero weights of [A](../../results/02/train.json) and zero coordinates of [B](../../results/06/train.json) or [C](../../results/10/train.json). The [untrained generator](../../results/15/eval.json) still had PPL 1,652.62. Its output also depends on the projections.

Run 18 reused those initial codes at the start of A’s block. The Pearson correlations of each complete initial code block with its trained hypernetwork target were +0.57779, −0.00224 and +0.00270 ([script](../../scripts/initialization.py), [values](../../results/initialization.json)). Shared random draws confound identity comparisons. A crossed experiment varying initialization independently of target could test whether the overlap explains A’s smaller error.

The [outer generator](../../results/18/train.json) has 705,472 parameters, 2.38% more than the three direct decoders combined (689,088). Identity-specific chunk codes account for 99.42% of those parameters. There was no parameter compression.

## Independent checks

I compared the seven training records with registered configurations and local export hashes, including all parent links and saved steps. I checked the [data manifest](../../results/data.json), score hashes and target counts, then recomputed the normalized objectives from per-tensor errors and frozen target variances. I inspected the [KL calculation](../../src/hyperhyperllm/evaluate.py) and saved aggregates. The archives omit logits, so I could not independently reconstruct KL. I ran no models.

Each condition scored 196,252 valid targets across 2,048 stories. I independently resampled the same story indices across conditions using PCG64 seed 20261217. In each of 10,000 draws I divided the sum of loss differences by the resampled token count, then applied the exponential minus one. The percentile intervals matched the published analysis and describe story variation conditional on these models. All 11 [paper pages](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/6b52d4631a64f518449d83d8238576e1786556f1/reports/paper.pdf) rendered legibly, including the per-target intervals and full KL matrices.
