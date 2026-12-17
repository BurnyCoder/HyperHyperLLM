# HyperHyperLLM

Can a network learn to build a second network that builds a language model? Here every weight in the last two networks is generated, including the word representations and output layer. The only optimizer in the main experiment updates the first network from the final story prediction errors.

We compare this with training the same small decoder directly and with generating it in one step. A separate experiment freezes trained models and asks how much of their behavior survives two rounds of weight reconstruction. All hypotheses are open. This is a research study and the small models may produce incoherent text.

[Research plan and to-do list](reports/plan.md) · [Preregistration](reports/preregistration.md) · [Run matrix](reports/runs.md) · [Progress](reports/progress.md) · [Literature](reports/literature-review.md) · [Methods](reports/standardized-methods-review.md) · [Prior art](reports/state-of-the-art-review.md) · [Collection](https://huggingface.co/collections/BurnyCoder/hyperhyperllm-6b2335577d950870b34590e2)

[Interactive explorer](https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/) · [Paper](reports/paper.pdf) · [Install, train and reproduce](docs/guide.md) · [Released checkpoints](https://huggingface.co/BurnyCoder/HyperHyperLLM) · [Current comparisons](#live-study-record)

![A prompt generates a hypernetwork that generates the full Transformer](docs/architecture.svg)

## Getting started

Use Python 3.12 and [uv](https://docs.astral.sh/uv/). For a fresh clone, run these commands in one PowerShell session at the repository root. They train and evaluate run 01, the prompt-conditioned model. The two private paths keep your checkpoints and scores separate from the published [results](results/) that ship with the clone.

```powershell
uv sync --frozen
$env:HH_HOME = '.private/reproduction-state'
$env:HH_RESULTS = '.private/reproduction'
uv run pytest -q
uv run hyperhyperllm prepare
uv run hyperhyperllm train --run 01
uv run hyperhyperllm evaluate --run 01
uv run hyperhyperllm generate --run 01 --prompt "Once upon a time"
uv run hyperhyperllm status
```

Reuse both settings to resume. To start a new reproduction, choose two unused directories. The [guide](docs/guide.md) covers the local dashboard, staged comparisons, data license and generation from a [released model](https://huggingface.co/BurnyCoder/HyperHyperLLM) without training.

## How the study works

A GRU reads the visible prompt. A nonlinear generator emits a full hypernetwork in parallel chunks. The generated hypernetwork emits a causal Transformer. Its continuation loss flows through both generation steps. We compare prompt, static, regenerated-per-token and single-vector dense generation. The staged variant instead fits known checkpoints by normalized squared error. The central claim concerns a paired loss difference across matched story windows. The [statistical protocol](reports/preregistration.md) separates training variability from uncertainty across stories.

|Order|Registered runs|Question|
|---|---|---|
|Primary|01–04|Do two generators beat one or direct training?|
|Reconstruction|06, 10, 15–18|Do the original models survive weight reconstruction?|
|[Post hoc initialization checks](reports/amendment-initialization.md)|74–81|Does the reconstruction advantage move when only the starting codes change?|
|Reconstruction ablations|19–44|How do the objective, generator architecture and number of targets affect fidelity?|
|Alternatives|52–53, 60–61, optional L, 68–69|How do conditioning frequency, scaling and dense emission affect quality and cost?|
|Delayed checks|13–14, 45, 58–59, 66–67|How sensitive are the findings to learning rate and duration?|
|Final seeds|05, 07–09, 11–12, 46–51, 54–57, 62–65, 70–73|How much do outcomes vary across seeds?|

See [all individual plans and resource estimates](reports/runs.md). No paid GPU compute. Local logs and restart checkpoints are private. Public results and figures will be derived from the run records.

The [independent review](reports/reviews/05-initialization.md) found that matching initial random draws improved reconstruction for all three inner generators. In the outer generator, moving the first block helped two targets and hurt the third. The [original preservation test](reports/reviews/04-reconstruction.md) still failed.

## Foundations

[HyperNetworks](https://arxiv.org/abs/1609.09106), [HyperHyperNetworks](https://proceedings.mlr.press/v139/lutati21a.html), [recurrent fast weight programmers](https://arxiv.org/abs/2106.06295), [weight reconstruction](https://arxiv.org/abs/2209.14733), [Theta](https://arxiv.org/abs/2612.25075) and its [project page](https://weightspacelabs.ai/theta/) motivate the comparisons. We train from scratch using [TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories). No external pretrained weights are used.

## Future work

- [ ] Use Transformers at all three levels.
- [ ] Train bigger models with more data.
- [ ] Generalize to n full weight generators.
- [ ] Investigate other modalities.
- [ ] Compare open-weight and frontier LLMs separately from matched training.

<!-- live-report -->
## Live study record

**Prompt conditioning** — Across 1 matched training seed, the loss with two generators was 0.0372 nats per token higher compared with one generator. The paired difference was +0.0372 (95% story interval +0.0336 to +0.0408). The result is preliminary. Lower loss means the model assigned more probability to the observed continuation on average. This does not measure story coherence.

**22/81 trained · 22 models evaluated · 58/199 scheduled evaluations completed.** 59 mandatory training runs remain. The optional scaling slot is counted once selected. Recorded training 10.72 min and evaluation 8.08 min. Remaining training forecast 425–2323 min (7.08–38.72 h) from the original estimates, excluding reviews, uploads and debugging. Local compute, no rented GPU.

Sampled GPU board energy was 0.0069 kWh across 44 measured stages out of 44. This includes other GPU activity and excludes the rest of the computer. Power before a process restart may be missing.

|Comparison|Seeds|Δ NLL|95% paired story interval|Verdict|
|---|---|---:|---|---|
|Prompt|[0]|0.03718|[0.03359, 0.04084]|preliminary|
|Prompt vs direct|[0]|0.14867|[0.14432, 0.15298]|preliminary|
|Prompt vs matched|[0]|0.17616|[0.17185, 0.18039]|preliminary|

Functional preservation across known checkpoints — contradicted. See the [paired estimates](results/analysis.json).

Negative differences favor the first model. Intervals describe variation across stories conditional on the trained checkpoints. Single-seed results are preliminary. Accuracy is a fraction. GPU and CPU are sampled means. Memory is the measured peak, with VRAM from the PyTorch allocator.

## Code assignment crossover · descriptive post hoc analysis

Cells show held-out negative log likelihood (NLL) in nats per target token. For each target, subtract the mean of the other two rows from the bold cell. Negative differences favor the designated assignment. The overall difference weights the three targets equally. Paired 95% story bootstrap intervals are unadjusted and conditional on these fitted models.

### Inner generator

The code seed matches the direct model seed on the diagonal. Initial projection weights stay fixed across rows.

Mean difference [95% interval] **-0.048312 [-0.048957, -0.047654]**.

|Assignment|Target 02|Target 06|Target 10|
|---|---:|---:|---:|
|Seed 0|**[2.925932](results/15/E05.0.npz)**|[2.968722](results/16/E05.0.npz)|[2.959568](results/17/E05.0.npz)|
|Seed 1|[2.976731](results/74/E05.0.npz)|**[2.917801](results/75/E05.0.npz)**|[2.961569](results/76/E05.0.npz)|
|Seed 2|[2.968039](results/77/E05.0.npz)|[2.965345](results/78/E05.0.npz)|**[2.911319](results/79/E05.0.npz)**|
|Difference [95% interval]|-0.046453 [-0.047488, -0.045405]|-0.049233 [-0.050277, -0.048167]|-0.049249 [-0.050400, -0.048086]|

### Outer generator

Roll +i gives target i the original first block of codes. All three inner generators shared an initialization, so this is a block assignment contrast without a unique seed match. Target order stays fixed.

Mean difference [95% interval] **-0.074022 [-0.078560, -0.069475]**.

|Assignment|Target 15|Target 16|Target 17|
|---|---:|---:|---:|
|Roll +0|**[3.057347](results/18/E06.0.npz)**|[4.592089](results/18/E06.1.npz)|[3.895240](results/18/E06.2.npz)|
|Roll +1|[3.127393](results/80/E06.0.npz)|**[4.236461](results/80/E06.1.npz)**|[5.064761](results/80/E06.2.npz)|
|Roll +2|[3.190241](results/81/E06.0.npz)|[4.728779](results/81/E06.1.npz)|**[4.783377](results/81/E06.2.npz)**|
|Difference [95% interval]|-0.101470 [-0.104672, -0.098297]|-0.423973 [-0.432202, -0.415629]|+0.303376 [+0.291940, +0.314776]|

**Reconstruction caveat** — A post hoc [initialization audit](results/initialization.json) found shared starting draws between source A and the first code tables at both levels. A’s advantage cannot be attributed to model identity alone. See the [reconstruction review](reports/reviews/04-reconstruction.md).

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|01|HyperHyperLLM prompt|0|evaluated|3.074|21.635|0.338|1.06|28.30|0.53|17.09|2.19|
|02|Direct Transformer|0|evaluated|2.926|18.646|0.363|0.81|10.23|0.15|20.14|1.78|
|03|Direct · matched|0|evaluated|2.898|18.140|0.369|0.82|11.17|0.15|18.59|1.78|
|04|HyperLLM prompt|0|evaluated|3.037|20.845|0.343|0.78|23.04|0.36|20.28|2.18|
|15|HN ← 02|0|evaluated|2.926|18.652|0.363|0.28|7.50|0.05|23.63|1.67|
|18|HHN ← 15,16,17|0|evaluated|3.848|46.910|0.231|0.45|11.87|0.07|25.05|1.67|
|52|HyperHyperLLM static|0|planned|—|—|—|—|—|—|—|—|
|53|HyperLLM static|0|planned|—|—|—|—|—|—|—|—|
|60|HyperHyperLLM token|0|planned|—|—|—|—|—|—|—|—|
|61|HyperLLM token|0|planned|—|—|—|—|—|—|—|—|
|68|HyperHyperLLM prompt dense|0|planned|—|—|—|—|—|—|—|—|
|69|HyperLLM prompt dense|0|planned|—|—|—|—|—|—|—|—|

[All runs](reports/progress.md) · [Experiment notes](reports/experiments/experiments.md) · [Held-out analysis](results/analysis.json)

![Development loss on the same small panel](docs/training.png)

![Reconstruction error](docs/reconstruction.png)

![First-seed held-out scores · descriptive](docs/comparison.png)

![Run 01 · weight samples](docs/maps-01.png)

![Run 18 · weight samples](docs/maps-18.png)

### 01 · HyperHyperLLM prompt

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom told her to play with her mom. She was so excited and she didn&#x27;t know what to do.

Suddenly, she heard a big, but she was too big and she was a big, but she was too big and she was a big and she had to go. She was so excited and she couldn&#x27;t find it.

After a big, she saw a big, she saw a big, but she was too big, but she was</pre>

### 02 · Direct Transformer

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said, &quot;I&#x27;m going to play with you. I want to play with her mom and play with her. It was a big, but it was too.

Suddenly, Lily&#x27;s mom came to the park. She was so excited to see the pet and she was very happy. She was so excited to see the patch and she was very happy. She was so happy to the patch and she was very happy.

A</pre>

### 03 · Direct · matched

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said &quot;Hello, I can&#x27;t worry, but it was too high. I&#x27;m so happy.

Suddenly, Lucy&#x27;s mom came to the park. She was so excited and she was very happy. She was so excited and she wanted to play with her. She was so excited and she wanted to play with her.

She said, &quot;I&#x27;m going to be careful. It&#x27;s a big, but it was too h</pre>

### 04 · HyperLLM prompt

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said, &quot;Hello, I can&#x27;t find your room.&quot;

Her mom smiled and said, &quot;I want to play with your toys.&quot;

Her mom smiled and said, &quot;I want to play with the perf. I want to play with the pet.&quot;

Max said, &quot;I want to play with the pet.&quot;

Then, the pull of the pull and said, &quot;I want</pre>

### 15 · HN ← 02

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said, &quot;I&#x27;m going to play with you. I want to play with her mom and play with her. It was a big, but it was too.

Suddenly, Lily&#x27;s mom came to the park. She was so excited to see the pet and she was very happy. She was so excited to see the patch and she was very happy. She was so excited to see the patch and she was very happy.

</pre>

### 18 · HHN ← 15,16,17

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said, &quot;I can I have to belong, you can&#x27;t being.&quot;

John was very excited. He was so excited. He was so excited. He was so excited. He was so excited to belong. He was so excited. He was so excited. He was so excited.

John was so excited. He was so excited. He was so excited. He was so excited. He was so excited.</pre>

## Visual guide

![Study overview](docs/social.png)

![Research poster](docs/poster.png)

![Explorer screenshot](docs/screenshot.png)
