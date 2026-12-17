# HyperHyperLLM

Can a network learn to build a second network that builds a language model? Here every weight in the last two networks is generated, including the word representations and output layer. The only optimizer in the main experiment updates the first network from the final story prediction errors.

We compare this with training the same small decoder directly and with generating it in one step. A separate experiment freezes trained models and asks how much of their behavior survives two rounds of weight reconstruction. All hypotheses are open. This is a research study and the small models may produce incoherent text.

[Research plan and to-do list](reports/plan.md) · [Preregistration](reports/preregistration.md) · [Run matrix](reports/runs.md) · [Progress](reports/progress.md) · [Literature](reports/literature-review.md) · [Methods](reports/standardized-methods-review.md) · [Prior art](reports/state-of-the-art-review.md) · [Collection](https://huggingface.co/collections/BurnyCoder/hyperhyperllm-6b2335577d950870b34590e2)

## How the study works

A GRU reads the visible prompt. A nonlinear generator emits a full hypernetwork in parallel chunks. The generated hypernetwork emits a causal Transformer. Its continuation loss flows through both generation steps. We compare prompt, static, regenerated-per-token and single-vector dense generation. The staged variant instead fits known checkpoints by normalized squared error. The central claim concerns a paired loss difference across matched story windows. The [statistical protocol](reports/preregistration.md) separates training variability from uncertainty across stories.

|Order|Registered runs|Question|
|---|---|---|
|Primary|01–04|Do two generators beat one or direct training?|
|Reconstruction|06, 10, 15–44|Do the original models survive weight reconstruction?|
|Alternatives|52–53, 60–61, optional L, 68–69|How do conditioning frequency, scaling and dense emission affect quality and cost?|
|Delayed checks|13–14, 45, 58–59, 66–67|How sensitive are the findings to learning rate and duration?|
|Final seeds|05, 07–09, 11–12, 46–51, 54–57, 62–65, 70–73|How much do outcomes vary across seeds?|

See [all individual plans and resource estimates](reports/runs.md). No paid GPU compute. Local logs and restart checkpoints are private. Public results and figures will be derived from the run records.

## Foundations

[HyperNetworks](https://arxiv.org/abs/1609.09106), [HyperHyperNetworks](https://proceedings.mlr.press/v139/lutati21a.html), [recurrent fast weight programmers](https://arxiv.org/abs/2106.06295), [weight reconstruction](https://arxiv.org/abs/2209.14733), [Theta](https://arxiv.org/abs/2612.25075) and its [project page](https://weightspacelabs.ai/theta/) motivate the comparisons. We train from scratch using [TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories). No external pretrained weights are used.

## Future work

- [ ] Use Transformers at all three levels.
- [ ] Train bigger models with more data.
- [ ] Generalize to n full weight generators.
- [ ] Investigate other modalities.
- [ ] Compare open-weight and frontier LLMs separately from matched training.
