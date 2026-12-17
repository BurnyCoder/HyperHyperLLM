# Generating every weight in one pass · First matched seed

17 December 2026 · [Plan](../plan.md) · [Registered comparisons](../preregistration.md) · [Paired analysis at this review](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/6c80b1119beaa5dedaf84a8a395388159e67bf66/results/analysis.json)

**Both dense models scored better than the small direct controls, but the simpler dense model had slightly lower loss.** Each dense generator emits the entire downstream vector in a single projection without chunk indices. This change brought a large increase in optimized parameters. The experiment cannot tell us whether removing the indices or increasing capacity caused the improvement.

## Scores and cost

Both dense arms still emit the original small decoder. L01 scales the decoder and uses chunked generators. Negative log likelihood (NLL) measures predictive loss in nats per target token. Perplexity (PPL) is its exponential. Lower is better for both. Accuracy counts correct top predictions. Parameters count independently optimized scalars. GPU memory is peak allocated training tensor memory. [Run 03 resumed](02-restart.md), which limits its memory record.

|Run and generator count|Parameters|NLL|PPL|Accuracy|Training min|GPU GiB|
|---|---:|---:|---:|---:|---:|---:|
|[01 · Chunked, two](../../results/01/eval.json)|279,040|3.07430|21.635|33.81%|[1.06](../../results/01/train.json)|0.533|
|[04 · Chunked, one](../../results/04/eval.json)|274,944|3.03712|20.845|34.27%|[0.78](../../results/04/train.json)|0.362|
|[L01 · Larger chunked, two](../../results/L01/eval.json)|1,099,072|2.52025|12.432|43.83%|[5.24](../../results/L01/train.json)|0.635|
|[68 · Dense, two](../../results/68/eval.json)|14,739,968|2.44462|11.526|44.77%|[2.01](../../results/68/train.json)|1.043|
|[69 · Dense, one](../../results/69/eval.json)|14,741,696|2.43947|11.467|44.97%|[1.66](../../results/69/train.json)|0.414|
|[02 · Direct](../../results/02/eval.json)|229,696|2.92563|18.646|36.32%|[0.81](../../results/02/train.json)|0.147|
|[03 · Direct, matched start](../../results/03/eval.json)|229,696|2.89814|18.140|36.87%|[0.82](../../results/03/train.json)|0.148|

The [two-generator score](../../results/68/E21.0.npz) minus the [one-generator score](../../results/69/E22.0.npz) was +0.00514 nats per token, paired 95% story interval [+0.00101, +0.00928]. This was a small disadvantage for the second generator at the first seed. Neither this contrast nor the separate scaling run replaces the main three-seed prompt comparison.

The larger [L01 model](../../results/L01/eval.json) reduced NLL by 0.55405 relative to [01](../../results/01/eval.json). Its four-layer decoder has 1,049,728 weights, compared with 229,696 in the two-layer decoder. Both decoder size and generator capacity changed. The [queue](../../src/hyperhyperllm/release.py) selected the first eligible architecture under the [time and memory rule](../../results/scaling.json) after reserving the mandatory work. L01 used microbatches of eight, accumulating over the same effective batch of 32 stories. No extra training stories were used.

## Why the dense results need a capacity control

In the [two-generator implementation](../../src/hyperhyperllm/model.py), a width-eight vector projects to all 1,837,576 parameters of the inner generator. Its first eight values form a hidden vector after activation and normalization. The rest form a matrix with eight columns that produces the decoder weights. In the single-generator arm, a width-64 vector projects directly to all 229,696 weights. Each small decoder coordinate therefore has 64 learned coefficients in the final root projection in either arm. Activation paths, bottlenecks and initialization differ.

The two-generator root has about 52.8 times as many optimized parameters as the main small chunked model and 13.4 times as many as L01. A direct decoder or chunked generator trained with comparable parameter and compute budgets would be informative in future work. No such matched claim is supported here.

## How much did prompt conditioning matter?

Exchanging only the generator's prompt across adjacent test stories increased [run 68 loss](../../results/68/E23.0.npz) by +0.000469 [+0.000188, +0.000757]. The decoder retained its own text. The small loss increase contrasts with the large [per-token swap effect](08-per-token.md). These interventions replace different amounts of context. A small average swap effect does not establish that the generated weights were constant. There is no matched swap for run 69 in the design.

The [spectrum diagnostic](../../src/hyperhyperllm/evaluate.py) centers generated weights over 32 development prompts and measures how many directions account for most variation. The participation ratio, the reciprocal sum of squared variance shares, was 3.22 for [68's intermediate weights](../../results/68/eval.json) and 3.65 for its decoder. The [69 decoder](../../results/69/eval.json) scored 4.34. This diagnostic describes variation across a small panel. It cannot determine the causal importance of those directions. Run 68 still repeats “She was so excited to see the party” on the first development story. Better next-token prediction does not guarantee a coherent ending.

## Evidence checks

I checked the saved model shapes, tensor counts, frozen configurations, initial and final export hashes, training counts, gradient diagnostics, split and tokenizer commitments, story-level scores and [public checkpoint digests](https://huggingface.co/BurnyCoder/HyperHyperLLM/tree/125de13b70cc9e52c522981d978ffc46ac8824e7/runs). Neither dense export contained a chunk code table. I traced [training](../../src/hyperhyperllm/train.py) and [evaluation](../../src/hyperhyperllm/evaluate.py) through the visible prompt and causal decoder. I found no future-token input to either generator.

I recomputed token-weighted NLL, accuracy and the participation ratios from saved data. Independently resampling stories for the depth comparison and whole donor pairs for the prompt swap reproduced the registered bootstrap estimates and interval bounds. The intervals condition on these fits, exclude training variability and have no multiplicity correction. Further learning-rate, training-duration and seed runs follow the original order.
