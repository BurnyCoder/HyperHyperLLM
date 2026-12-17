# How much did the training settings matter?

17 December 2026 · [Preregistration](../preregistration.md) · [Run definitions](../runs.md) · [First-seed comparisons](08-per-token.md)

**All three two-generator models improved when the peak learning rate doubled.** Halving it hurt each model. These effects are larger than the first-seed differences between one and two generators at the original rate. The [direct](../../results/02/eval.json) and single-generator models did not receive equivalent sweeps. Comparing their default scores against a favorable rate here cannot identify a benefit of adding generators. The seed replications retain their [original settings](../../design.json).

## Learning rate

Training used the same warmup and cosine decay schedule within each group. NLL is the average negative log probability assigned to each actual continuation token, in nats. Smaller values indicate better prediction. Accuracy is the fraction of correct top guesses. Each difference subtracts the matching schedule at the original peak rate of 0.001. The intervals are descriptive.

|Run and conditioning|Peak rate|NLL|Accuracy|Training min|Δ NLL [95% story interval]|
|---|---:|---:|---:|---:|---:|
|[13 · Prompt](../../results/13/eval.json)|0.0005|3.4220|28.63%|[0.82](../../results/13/train.json)|+0.3477 [+0.3434, +0.3520]|
|[01 · Prompt](../../results/01/eval.json)|0.001|3.0743|33.81%|[1.06](../../results/01/train.json)|Reference|
|[14 · Prompt](../../results/14/eval.json)|0.002|2.7722|38.90%|[0.79](../../results/14/train.json)|-0.3021 [-0.3068, -0.2974]|
|[58 · Static](../../results/58/eval.json)|0.0005|3.4114|28.81%|[0.69](../../results/58/train.json)|+0.3298 [+0.3257, +0.3340]|
|[52 · Static](../../results/52/eval.json)|0.001|3.0816|33.76%|[0.90](../../results/52/train.json)|Reference|
|[59 · Static](../../results/59/eval.json)|0.002|2.7804|38.72%|[0.69](../../results/59/train.json)|-0.3012 [-0.3057, -0.2965]|
|[66 · Per token](../../results/66/eval.json)|0.0005|3.3430|30.60%|[63.65](../../results/66/train.json)|+0.3369 [+0.3329, +0.3411]|
|[60 · Per token](../../results/60/eval.json)|0.001|3.0061|35.63%|[74.37](../../results/60/train.json)|Reference|
|[67 · Per token](../../results/67/eval.json)|0.002|2.7308|39.98%|[63.98](../../results/67/train.json)|-0.2752 [-0.2795, -0.2710]|

The advantage of regenerating weights at every token over generating them once per prompt was smaller at the higher rate. Training remained much slower. [Run 67](../../results/67/eval.json) still repeats “She was so excited to see her mom and dad” on the first development story. This sweep gives limited evidence about the shape of the learning-rate response outside the tested range or under other initializations.

## Training duration in the separate reconstruction experiment

**Earlier inner checkpoints were worse on their own but better targets for a fully trained outer generator.** A shorter outer fit instead made all three reconstructions worse. These are different interventions. An earlier checkpoint here is a point along the original schedule, without compressing its learning-rate decay into fewer steps.

The first reconstruction uses the inner generator to reproduce a direct decoder. The second uses the outer generator to reproduce an inner generator and then the decoder. Each cell below is held-out NLL. Full means 4,096 fitting updates. Early means 1,024.

|Original|Direct|Inner full|Inner early|Both full|Outer early, inner full|Outer full, inner early|Last column of scores minus both full [95% interval]|
|---|---:|---:|---:|---:|---:|---:|---:|
|A|2.9256|2.9259|2.9344|3.0573|3.4443|3.0330|-0.0244 [-0.0268, -0.0219]|
|B|2.9176|2.9687|3.2616|4.5921|6.7912|3.8785|-0.7136 [-0.7235, -0.7034]|
|C|2.9075|2.9596|3.2357|3.8952|5.8121|3.5913|-0.3040 [-0.3106, -0.2971]|

The equal-weight mean difference from using earlier inner targets was −0.3473 nats per token [−0.3513, −0.3431]. The largest change was on B. All three final point estimates still exceed the original five percent perplexity tolerance. The [original preservation conclusion](04-reconstruction.md) stands. The result does not identify why earlier weights were easier to reproduce functionally.

### Which files support each comparison?

- **Direct and inner fits.** A, B and C are [02](../../results/02/eval.json), [06](../../results/06/eval.json) and [10](../../results/10/eval.json). Full inner fits are [15](../../results/15/eval.json), [16](../../results/16/eval.json) and [17](../../results/17/eval.json).
- **Both full.** [18](../../results/18/eval.json) fits the final weights of 15–17. [45](../../results/45/train.json) instead fits their earlier weights from the same starting tensors as 18.
- **Earlier checkpoints.** The [45 evaluation](../../results/45/eval.json) stores three sets of scores. E06 measures the full run 45. The early E05 entries measure intermediate checkpoints of 15–17, and early E06 measures the intermediate checkpoint of 18. The [evaluation code](../../src/hyperhyperllm/evaluate.py) loads those four distinct [weight files](../../docs/guide.md). The common folder groups the analyses.

## Checks and limitations

I checked [split commitments](../../results/data.json), tokenizer, configurations, counts, model and score hashes, and the step-specific parent links. Within each learning-rate group the initial tensors were identical. The initial weights of runs 18 and 45 matched. I independently checked that each outer endpoint's comparison against the inner fit used the corresponding early or full checkpoint. The [Hub release](https://huggingface.co/BurnyCoder/HyperHyperLLM/tree/b1391c667160652915c9f71fa9f04c86b485dda8/runs) listed matching final digests at phase completion.

I recomputed NLL and accuracy from the saved story totals. For each descriptive interval I resampled the same stories across conditions, summed paired loss differences and divided by resampled target counts. The three-target average uses the mean difference per story before resampling. The [registered bootstrap](../preregistration.md) uses 10,000 draws and a PCG64 stream seeded with 20261217. These unadjusted intervals capture variation over stories conditional on the trained checkpoints. They exclude training variation and cannot justify selecting settings from test results.
