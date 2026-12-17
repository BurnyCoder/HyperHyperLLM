# Static generators · First matched seed

17 December 2026 · [Protocol](../preregistration.md) · [Paired results](../../results/analysis.json) · [Data](../../results/data.json)

**Both static models learned. The second generator increased loss.** A static generator emits weights shared by every story. The decoder still reads the story prefix. With either one or two generators, training backpropagates continuation loss through every generated tensor to a single optimized root. In the [staged study](06-staged-ablations.md) the generators instead fitted frozen weights in separate training runs.

## How did the alternatives compare?

The [evaluation](../../src/hyperhyperllm/evaluate.py) measures negative log likelihood (NLL) in nats per target token. Lower NLL and perplexity (PPL) favor the model that assigned more probability to the actual continuations. Accuracy measures how often the top prediction was correct. Training time includes in-process diagnostics. GPU memory is peak allocated tensor memory during training. Run 03 [resumed](02-restart.md), so its memory record covers only the resumed process.

|Run and generator count|Optimized parameters|NLL|PPL|Accuracy|Training seconds|GPU GiB|
|---|---:|---:|---:|---:|---:|---:|
|[01 · Prompt, two](../../results/01/eval.json)|279,040|3.07430|21.635|33.81%|[63.8](../../results/01/train.json)|0.533|
|[04 · Prompt, one](../../results/04/eval.json)|274,944|3.03712|20.845|34.27%|[46.9](../../results/04/train.json)|0.362|
|[52 · Static, two](../../results/52/eval.json)|237,888|3.08158|21.793|33.76%|[54.3](../../results/52/train.json)|0.162|
|[53 · Static, one](../../results/53/eval.json)|233,792|3.02365|20.566|34.48%|[52.4](../../results/53/train.json)|0.155|
|[02 · Direct](../../results/02/eval.json)|229,696|2.92563|18.646|36.32%|[48.9](../../results/02/train.json)|0.147|
|[03 · Direct, matched start](../../results/03/eval.json)|229,696|2.89814|18.140|36.87%|[49.2](../../results/03/train.json)|0.148|

The direction of the static depth comparison agrees with the [prompt comparison](03-comparisons.md) for this seed. Conditioning on the prompt gave slightly lower loss in the two-generator comparison and slightly higher loss with one generator. The prompt arms also add a trainable prefix encoder and change the computation per story. These differences prevent attributing the entire change to prompt information. Both direct models had lower loss than any of these generated models. Greedy continuations remain repetitive. For example, on the same opening about Lucy, [52](../../results/52/eval.json) repeats “she was a big” and [53](../../results/53/eval.json) repeats “to the store”.

## Paired checks on the static models

|Comparison|Change in NLL|95% story interval|
|---|---:|---:|
|Two minus one generator|+0.05793|[+0.05443, +0.06152]|
|Perturb generated inner network|+0.00389|[+0.00344, +0.00433]|
|Perturb generated decoder|+0.00233|[+0.00199, +0.00268]|

The first row compares [52](../../results/52/E03.0.npz) with [53](../../results/53/E03.0.npz). The other rows compare [inner perturbation](../../results/52/E08.0.npz) or [decoder perturbation](../../results/52/E08.1.npz) with the unmodified two-generator model. Noise was scaled to one percent of each tensor's root mean square. These small increases measure sensitivity to the particular perturbations. Each intervention used one fixed direction per tensor. The intervals exclude variation over noise draws and training seeds. All three are descriptive. The primary outcome still requires the other prompt seeds.

## Independent checks

I checked the six configurations, data manifest, saved initial and final hashes, update counts, training target counts and score commitments. Both static roots matched the corresponding prompt model's initial code and projection tensors exactly. The additional conditioning projection started at zero. I checked the [static path](../../src/hyperhyperllm/model.py) for dependence on the generator input and the [training path](../../src/hyperhyperllm/train.py) for valid gradients. Each static model improved on its own development loss and its [initial](../../results/52/E04.0.npz) [held-out scores](../../results/53/E04.0.npz).

I recomputed token counts from the prepared windows, checked per-story counts, then recomputed the token-weighted losses and accuracies. A second calculation using story multiplicities on the registered bootstrap draws reproduced the [analysis](../../src/hyperhyperllm/analysis.py) estimates and intervals within numerical precision. The [Hub](https://huggingface.co/BurnyCoder/HyperHyperLLM/tree/b40546598c2c97af52cb66d15c74b9777ff2deda/runs) listed matching final checkpoint digests for every released model at the [evaluation revision](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/tree/5903a812fb3fa3399a177a5e3dd9e5d05a6d881a).

The next comparison regenerates weights from each currently visible prefix. I checked that training and scoring stop the prefix before the predicted token. The swapped control uses only positions valid for both donor and recipient and resamples whole donor pairs. The [registered budget rule](../preregistration.md) uses timing and development evidence for feasibility.
