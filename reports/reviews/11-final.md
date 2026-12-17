# Final review of generator depth and seed sensitivity

17 December 2026 · [Frozen protocol](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/907f5a62c21365c9cd0da014bf3838206b5c9eb4/reports/preregistration.md) · [Dated amendment](../amendment-initialization.md) · [Archived results before review](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/tree/5bc1721/results)

**The extra generator raised next-token loss on every matched seed.** This includes the primary prompt experiment and the descriptive static, per-token and dense comparisons. Both direct controls also beat the two-generator prompt model on every seed. The networks learned from text and produced continuations, often with loops or abrupt changes of subject. Prediction loss measures the probability of the recorded continuation. We did not perform a blinded evaluation of story quality.

- [Three-seed means, model sizes and training times](../progress.md#results-across-three-training-seeds)
- [Individual differences, sample standard deviations and ranges](../progress.md#seed-sensitivity)
- [Paired story intervals, controls and reconstruction estimates](../../results/analysis.json)
- [Complete continuation examples](../../README.md#one-opening-different-continuations)

## What the comparison can distinguish

The [implementation](../../src/hyperhyperllm/model.py) generates the entire inner network, including its codes, and the complete decoder. In end-to-end training, gradients flow through the generated tensors to the outer parameters. The comparisons use the same decoder size, training stories and scored positions. They differ in computation, conditioning path and optimized parameter count. In particular, emitting every weight at once gave the highest average accuracy among the repeated models, with far more optimized parameters than chunking. This does not isolate a causal benefit of removing chunk indices. The [larger decoder](09-dense-and-scaling.md) has only one seed.

The [learning-rate check](10-sensitivity.md) found a larger change than the depth differences at the original rate. The same sweep was unavailable for the one-generator and direct controls. We retained the registered rate for every repeat. Conclusions apply to these trained configurations. A balanced sweep with model selection on development data and a new test set would address optimizer sensitivity.

## Did the generated weights use the story?

The [prefix intervention](../progress.md#token-conditioning-swaps) changed only the generator’s input. The decoder kept its own visible text. Loss increased for every donor pair on each seed. Freezing weights after the opening also impaired prediction. Swapping the opening in prompt-only models had a much smaller effect. For dense run 72 the [paired interval](../../results/analysis.json) includes zero. A swap can create an unfamiliar pairing of decoder and generator inputs. These tests establish sensitivity to conditioning within the fitted models and cannot identify which story features the generator encodes.

## What survived separate training?

The [reconstruction table](../progress.md#reconstruction-repeats) follows the same three direct checkpoints. Runs 46–48 used distinct starts to fit their weights. Run 49 kept the original outer initialization and learned those new inner targets. Runs 50 and 51 changed the outer seed while keeping the original inner targets. These are separate sensitivity checks with shared components. Counting them as independent replications of the entire pipeline would overstate the evidence.

For each target of [18](../../results/18/eval.json), [49](../../results/49/eval.json), [50](../../results/50/eval.json) and [51](../../results/51/eval.json), the intended original had the smallest KL divergence among the three originals. That means its predictive distribution was closest by this measure. Each twice-reconstructed model still exceeded the registered perplexity tolerance on its own target. The formal preservation decision uses only the [original experiment](04-reconstruction.md). All targets were seen during fitting.

The [starting-weight check](../../docs/guide.md#verify-the-staged-initialization-audit) found a further complication. After applying the decoder initialization scaling, the first outer block matched the initial draws of A in 18 and 49, B in 50 and C in 51 across the entire decoder-length prefix. The block stayed assigned to A. The distinct inner starts in 46–48 had no such match. Reusing draws does not imply that the trained weights are identical. The [post hoc crossover](05-initialization.md) tests assignment more directly and remains separate from the primary analysis.

## Evidence checks and limitations

I checked configurations, training steps, parent hashes including the early checkpoints, tokenizer and split commitments, score hashes and target counts. I recomputed held-out NLL, perplexity and accuracy from the saved story totals, and independently reproduced the paired contrasts by weighting each story by its bootstrap multiplicity. The [analysis](../../src/hyperhyperllm/analysis.py) uses the same resampled stories across seeds, normalizes by valid tokens and resamples donor pairs together for swaps. Token swaps compare the common valid positions only. The [scoring code](../../src/hyperhyperllm/evaluate.py) uses visible prefixes. Exact and near-duplicate screening in the [data pipeline](../../src/hyperhyperllm/data.py) cannot rule out every paraphrase.

The intervals describe uncertainty over stories conditional on the fitted checkpoints. Language model training seeds vary both the initial draws and data order. Three seeds provide little precision about performance under new training conditions. Only the prompt depth contrast is confirmatory. Secondary comparisons and controls use unadjusted intervals. The amendment followed inspection of the original reconstruction results. A fresh dataset and independently seeded sources and generators would provide stronger evidence about generalization.

The [resource ledger](../progress.md#measured-resources) excludes publication and review. The [run 03 interruption](02-restart.md) limits telemetry coverage. The scale slot selected L01. L02 and L03 were alternatives for the same slot. No mandatory training or evaluation remains. [Rebuild the study](../../README.md#getting-started) from the published archives without training new models.
