# Regenerating weights at every token · First matched seed

17 December 2026 · [Preregistration](../preregistration.md) · [Data](../../results/data.json) · [Analysis at this review](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/23aeea6cd388e56f88dd6d45644f01f6f43aa093/results/analysis.json)

**Regenerating weights improved prediction at both depths. Adding a second generator increased loss under all three schedules.** The one-generator token model came closest to the direct Transformer among these generated models. Both direct controls still assigned higher probability to the actual continuations. All comparisons here use the first seed. The primary three-seed prompt comparison remains open.

## What changed?

The [token models](../../src/hyperhyperllm/train.py) generate a full decoder at every prediction using exactly the visible prefix. Run 60 generates an intermediate network first. Run 61 skips that step. The decoder reads the same prefix in both cases. Prompt models generate weights once per story. Static models share weights across stories. All eight fits consumed the same number of valid continuation targets with the same small decoder shape.

NLL is negative log likelihood in nats per target token. PPL is its exponential, perplexity. Lower is better for both. Accuracy is the fraction of correct top predictions. Params count optimized scalars. The [speed test](../../src/hyperhyperllm/evaluate.py) uses median batch-one time for a forced continuation after initial materialization. It includes subsequent re-generation and recomputes prefixes in every arm. Training can process the whole continuation in parallel for prompt and static models, so the training time ratio is much larger than the decoding ratio. [Run 03 resumed](02-restart.md).

|Run and generator count|Params|NLL|PPL|Accuracy|Training min|Decode tokens/s|
|---|---:|---:|---:|---:|---:|---:|
|[01 · Prompt, two](../../results/01/eval.json)|279,040|3.07430|21.635|33.81%|[1.06](../../results/01/train.json)|179.5|
|[04 · Prompt, one](../../results/04/eval.json)|274,944|3.03712|20.845|34.27%|[0.78](../../results/04/train.json)|203.7|
|[52 · Static, two](../../results/52/eval.json)|237,888|3.08158|21.793|33.76%|[0.90](../../results/52/train.json)|190.9|
|[53 · Static, one](../../results/53/eval.json)|233,792|3.02365|20.566|34.48%|[0.87](../../results/53/train.json)|175.5|
|[60 · Per token, two](../../results/60/eval.json)|279,040|3.00609|20.208|35.63%|[74.37](../../results/60/train.json)|163.2|
|[61 · Per token, one](../../results/61/eval.json)|274,944|2.95899|19.279|36.23%|[69.03](../../results/61/train.json)|177.6|
|[02 · Direct](../../results/02/eval.json)|229,696|2.92563|18.646|36.32%|[0.81](../../results/02/train.json)|200.0|
|[03 · Direct, matched start](../../results/03/eval.json)|229,696|2.89814|18.140|36.87%|[0.82](../../results/03/train.json)|203.6|

As a descriptive check, changing from prompt to token reduced NLL by 0.06822 with two generators and 0.07813 with one. Both changes also cost substantially more computation. On the fixed Lucy prompt, [60](../../results/60/eval.json) repeatedly mentions a mouse and [61](../../results/61/eval.json) repeatedly mentions a butterfly. The evaluation does not establish coherent story generation.

## Did the extra generator help?

Each row subtracts the one-generator loss from the two-generator loss. Positive values favor one generator. The paired intervals measure story uncertainty conditional on these fits. The equal-weight mean across schedules was +0.04740 [+0.04468, +0.05015]. The three schedules share stories and a seed and cannot be treated as independent replications.

|Schedule|Δ NLL|95% paired interval|
|---|---:|---:|
|Prompt|+0.03718|[+0.03359, +0.04084]|
|Static|+0.05793|[+0.05443, +0.06152]|
|Token|+0.04710|[+0.04324, +0.05089]|

## Did run 60 use the changing weights?

The [interventions](../../src/hyperhyperllm/evaluate.py) changed only the generator input or generated tensors. The decoder kept its own story. The comparison is against the same fitted model on identical valid positions.

|Intervention|Targets|NLL|Accuracy|Δ NLL [95% interval]|
|---|---:|---:|---:|---:|
|[Exchange prefixes between stories](../../results/60/E18.0.npz)|195,926|4.73621|14.99%|+1.73022 [+1.71647, +1.74383]|
|[Freeze weights at the initial prompt](../../results/60/E12.0.npz)|196,252|4.69945|15.34%|+1.69336 [+1.66833, +1.71876]|
|[Perturb the generated inner network](../../results/60/E19.0.npz)|196,252|3.00971|35.52%|+0.00362 [+0.00320, +0.00406]|
|[Perturb the generated decoder](../../results/60/E19.1.npz)|196,252|3.00819|35.60%|+0.00210 [+0.00178, +0.00242]|

Swapping prefixes raised aggregate loss in every donor pair. Only positions valid in both stories were retained, excluding 326 targets. The aligned reference scored 3.00599 NLL and 35.63% accuracy. Freezing uses the original prompt's weights for the rest of each story. Both changes caused large losses, whereas one fixed Gaussian perturbation at one percent of tensor root mean square had a small effect at each level.

This is strong evidence that the trained model depends on up-to-date prefix information reaching the generator. Swaps and freezes can create unusually mismatched inputs and weights. They cannot establish that the second generator is necessary, that the model uses long-range context, or that the mechanism generalizes across seeds. Run 61 has no corresponding swap or freeze in the [design](../../design.json), so the intervention effects cannot be compared across depths.

## Independent checks and budget

I verified the tokenizer, data and checkpoint digests, registered configurations, score archives, target counts, final gradient diagnostics and the [public checkpoint list](https://huggingface.co/BurnyCoder/HyperHyperLLM/tree/2b90966e3195bbb25f464c29607fd84c3e2c5b3c/runs). Within each depth the initial prompt and per-token tensors matched exactly. The static model shared their initial root tensors. I recomputed accuracy and token-weighted losses and checked swap counts against the shorter continuation within each pair. The stored reference losses matched the unmodified scores exactly wherever the whole story was retained.

I reproduced the [paired bootstrap](../../src/hyperhyperllm/analysis.py) with the registered random stream, using whole stories for ordinary contrasts and adjacent donor pairs for swaps. The per-token depth contrast, intervention estimates and equal-weight average agreed with the published analysis. The unadjusted intervals exclude training variability. The extra cross-schedule comparisons are descriptive.

At measured training and evaluation times, the remaining token fits require about 7.59 hours. The [queue](../../src/hyperhyperllm/release.py) reserves about 20.28 hours for all mandatory work before considering the optional slot. The original full training budget remains feasible. The registered scaling order uses development improvement, memory and time. No held-out score determined the scaling decision.
