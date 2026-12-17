# First prompt comparison · Seed 0

17 December 2026 · [Preregistration](../preregistration.md) · [Run order](../runs.md) · [Published analysis](../../results/analysis.json)

**Preliminary result.** At seed 0, adding the second generator increased perplexity by 3.79% relative to one generator. Both direct decoders outperformed the two-generator chain, including the control initialized from its own generated decoder. The registered primary comparison still needs seeds 1 and 2. Continue the planned order without selecting settings from these test results.

Lower NLL means better continuation prediction. Each difference below is **run 01 minus the listed model** in nats per target token. Positive values favor the comparator. Training records link from the parameter counts.

| Model and story scores | Optimized parameters | Training seconds | NLL | Perplexity | Accuracy | Difference [95% interval] |
|---|---:|---:|---:|---:|---:|---:|
| [01 · Two generators](../../results/01/E09.0.npz) | [279,040](../../results/01/train.json) | 63.81 | 3.074304 | 21.635 | 33.81% | — |
| [02 · Direct](../../results/02/E02.0.npz) | [229,696](../../results/02/train.json) | 48.89 | 2.925634 | 18.646 | 36.32% | +0.148670 [0.144317, 0.152981] |
| [03 · Matched direct](../../results/03/E02.0.npz) | [229,696](../../results/03/train.json) | 49.22 | 2.898144 | 18.140 | 36.87% | +0.176160 [0.171845, 0.180388] |
| [04 · One generator](../../results/04/E09.0.npz) | [274,944](../../results/04/train.json) | 46.94 | 3.037124 | 20.845 | 34.27% | +0.037181 [0.033592, 0.040845] |

## What was held constant

The [loader](../../src/hyperhyperllm/data.py) permutes the 65,536 training rows once with PCG64 seeded at zero. The [training loop](../../src/hyperhyperllm/train.py) takes consecutive groups of 32. I checked the archived configurations against the [design](../../design.json), the [manifest](../../results/data.json) digest, logged learning rates, 2,048 completed updates and 6,283,883 supervised tokens per run. These records support identical input order. They do not include an independent per-batch trace.

The [calibration code](../../src/hyperhyperllm/model.py) gives 03 the initial decoder of 01 and gives 04 its initial inner generator. The [existing CPU test](../../tests/test_model.py) compares logits within tolerance at seed 9. On GPU at seed 0, the first logged decoder tensor standard deviations for 03 and 04 differed from 01 by at most 1.50 × 10⁻⁸. Initial development NLLs were 7.419769, 7.419764 and 7.419765 for 01, 03 and 04. This supports a close numerical match. Run 02 has independent initialization.

The [first attempt at 03](../../results/03/train-attempts.json) stopped during a [dashboard refresh](02-restart.md). The exact exception remains unknown. The private log confirmed a restart at update 1,280. Reported time omits discarded updates, and hardware telemetry covers the resumed process.

## Independent checks

I used the archived arrays directly, without running models or the study's analysis code. I checked SHA-256 digests, tokenizer and ordered split identities, final checkpoint identifiers and per-story token counts. For each scored endpoint, total loss and total correct predictions were divided by the same 196,252 valid targets across 2,048 stories. Perplexity is the exponential of mean negative log likelihood (NLL).

I independently recomputed 10,000 paired story bootstrap draws using PCG64 seed 20261217, counting each story's multiplicity in each draw. Each ratio uses resampled sums of paired loss differences and target counts. All three differences and interval endpoints reproduced the published seed-zero analysis within 10⁻¹². The central 95% intervals measure story variation conditional on these checkpoints. They exclude training-seed uncertainty. Direct controls are descriptive, with no adjustment for multiple comparisons.

The [01](../../results/01/eval.json), [02](../../results/02/eval.json), [03](../../results/03/eval.json) and [04](../../results/04/eval.json) examples used the same three development prompts and references. All twelve greedy continuations reached the 96-token cap without an end marker. This small panel cannot establish coherence. The matched decoder size and data leave differences in optimized parameter counts, prompt pathways and compute, limiting attribution to depth alone.
