# HyperHyperLLM

## In plain English

HyperHyperLLM uses three neural networks. The first generates all the weights for the second. The second generates all the weights for the third, which writes the story. **The system learned to continue stories, but simpler models predicted what came next more accurately in our [main test](#results-across-three-training-seeds).**

Take [Lucy’s story](#one-opening-different-continuations). She wants to watch a movie, but there’s no TV at home. The first AI reads that opening and generates the second AI’s **weights**, the numbers that control how it responds. The second does the same for the storyteller. The storyteller writes “mom told her to play with her mom” and soon starts repeating itself.

We trained the models on short English stories and tested them on stories they hadn’t seen. Training the storyteller directly worked best in the main test. A single AI that generates weights for the storyteller also beat HyperHyperLLM. That advantage held even when we [regenerated the storyteller’s weights at every prediction](#alternative-methods-across-three-training-seeds), which took much longer. At the starting learning rate (0.001), prompt-conditioned generators behaved almost the same whichever story opening they were given. At higher tuned learning rates their output depended more on the opening: most clearly for the dense one-generator model on every training seed, while for the dense two-generator model it varied from seed to seed.

HyperHyperLLM pulled ahead in one trial when we [let it make larger changes as it learned](reports/reviews/10-sensitivity.md). So we [gave every model the same chance](#does-the-ranking-survive-equal-learning-rate-tuning): each tried the same learning rates, and we picked each model’s best setting on separate practice stories before testing. After this tuning, from best to worst, the order was the directly trained storyteller, then the directly trained storyteller that started from HyperHyperLLM’s weights, then the single generator, then HyperHyperLLM. The single generator still beat HyperHyperLLM. Several models had picked the highest learning rate we tried, so we [tried higher ones too](reports/amendment-tuning-extension.md). That did not change the order.

We also tried [copying storytellers we had already trained](#what-survives-reconstruction). One copy came unusually close; a later post hoc check suggests this was mostly because it shared some starting values with the original. When we taught another AI to recreate the copiers, every rebuilt storyteller made worse predictions than the original.

[![One-image summary for X showing the generated networks and prompt comparison](docs/social.png)](docs/social.png)

---

**At the registered learning rate, all three neural baselines beat HyperHyperLLM on every seed.** The [main test](reports/preregistration.md) asked whether adding a second weight generator helps a small Transformer predict the next token in a short English story. We compared it with one generator and two directly trained Transformers.

HyperHyperLLM reads a story opening and writes every weight of a second network. That network writes every weight of the Transformer that continues the story. We held the decoder size and training stories fixed. The number of parameters we trained and the time each model took differed.

### Results across three training seeds

|Prompt experiment|Loss ↓|Accuracy ↑|Parameters|Min/fit|Runs|
|---|---:|---:|---:|---:|---|
|HyperHyperLLM · two generators|3.0588|34.15%|279,040|1.02|[01](results/01/eval.json) · [05](results/05/eval.json) · [09](results/09/eval.json)|
|HyperLLM · one generator|3.0133|34.94%|274,944|0.87|[04](results/04/eval.json) · [08](results/08/eval.json) · [12](results/12/eval.json)|
|Direct Transformer|2.9169|36.47%|229,696|0.77|[02](results/02/eval.json) · [06](results/06/eval.json) · [10](results/10/eval.json)|
|Direct · matched start|**2.8836**|**37.23%**|229,696|0.82|[03](results/03/eval.json) · [07](results/07/eval.json) · [11](results/11/eval.json)|

**Lower loss is better.** It means the model gave more probability to the actual next tokens. Accuracy counts correct top guesses. Each row averages three runs with different random seeds. Parameters count the weights the optimizer updated. The matched direct model started with the same decoder weights as HyperHyperLLM.

**The main comparison** was two generators against one. Adding the second changed loss by **+0.0455 nats per token** (95% paired story interval +0.0435 to +0.0475). Geometric mean perplexity was **4.66% higher**. The interval describes variation across test stories for these fitted models. [Paired analysis](results/analysis.json)

**Starting values alone moved loss by a similar amount.** The two direct models differ only in their starting weights: the matched draw is the direct draw transformed blockwise by a 32×32 orthogonal matrix with the same per-tensor scale. Starting from HyperHyperLLM’s initial decoder lowered loss on all three registered seeds at 0.001, by 0.0202 to 0.0524 nats per token. Extending this check to seeds 0–11 gave mean Direct − Matched = +0.0200 (p = 0.0005) at 0.001 and -0.0027 (p = 0.4728) at 0.032. After 200 steps at 0.001 the gap was already present on seeds 0–11 (+0.0149, 10/12 positive) but not on 12 fresh seeds 100–111 (-0.0016, 5/12), so it is specific to the seeds used and remains unexplained. Effects of the main comparison’s size can therefore arise from initialization sensitivity. [Independent audit](reports/reviews/16-independent-audit.md)

**Did tuning change the ranking?** On the first seed, raising only HyperHyperLLM’s peak learning rate from 0.001 to 0.002 lowered its loss from 3.0743 to 2.7722, beating the baselines at their original 0.001 settings (exploratory, scored on test). When the four primary arms later received equal development-set learning-rate tuning, all three baselines again beat HyperHyperLLM ([equal tuning](#does-the-ranking-survive-equal-learning-rate-tuning)). [Learning-rate comparison](reports/reviews/10-sensitivity.md) · [Run 14](results/14/eval.json)

**What worked?** On the first seed, HyperHyperLLM beat the [bigram baseline](results/02/eval.json), which uses only the previous token (33.81% versus 22.80% accuracy). The generated stories still repeated phrases.

**Did the generated weights use context?** Only weakly at the registered 0.001 learning rate, unless the generators rebuilt weights at every token. There, [swapping their input between stories](results/analysis.json) raised loss by +1.43 to +1.73 nats per token, on all 1,024 story pairs. At 0.001, swapping the opening given to the prompt-conditioned two-generator models changed loss by only +0.0015 to +0.0025 nats per token, raising it on 58%–62% of pairs (dense generators at 0.001: at most +0.0008). So at the registered learning rate the prompt-conditioned decoders were nearly static across stories. At higher tuned learning rates prompt dependence grew, by an amount that differed between models and, for the dense two-generator model, between seeds. The decoder still saw the original text in every swap. Prompt use grew with the learning rate: at the chunked two-generator model’s tuned rate (0.008) the swap raised loss by +0.0098 to +0.0169; on seed 0, dense two-generator swaps grew to +0.0227 at 0.008 and +0.0999 at 0.016. At 0.008 across seeds 0–2, dense one-generator swaps raised loss by +0.0920 to +0.1447, and dense two-generator swaps by +0.0227, +0.0010, +0.0980 on seeds 0, 1 and 2 [(audit V2)](results/audit/summary.json). [By rate](#does-the-ranking-survive-equal-learning-rate-tuning)

**Could we rebuild trained models instead?** After two rounds of [weight reconstruction](#what-survives-reconstruction) at the registered 0.001 learning rate, the models failed the prespecified +5% perplexity preservation test. In a post hoc follow-up, shared starting values explained most of the unusually close first-round fits. In one exploratory audit fit at learning rate 0.016, refitting the first round from seeds not shared with the targets and then the second round gave perplexity changes of 02: +0.96%, 06: +4.42%, 10: +1.35% (preserved). Raising only the second round to 0.016 still failed (02 +0.04%, 06 +5.27%, 10 +5.34%). That fit changed both the learning rate and the starting values, so it is consistent with an optimization bottleneck at 0.001 but does not isolate one.

### Does the ranking survive equal learning-rate tuning?

The [registered amendment](reports/amendment-tuning.md) gives the four primary arms the same search: peak learning rates 0.001, 0.002, 0.004, 0.008, 0.016 on seeds 0–2 (static and dense arms on seed 0; token-conditioned arms were not tuned). Each arm's rate was chosen by mean NLL on 512 development stories. Test NLL was computed for every cell for transparency, as registered, but never entered the selection. **All 80 grid cells were scored; none failed.**

|Arm|Selected rate|Dev NLL (mean)|Test NLL tuned|Test NLL at 0.001|Runs|
|---|---:|---:|---:|---:|---|
|HyperHyperLLM · two generators|0.008|2.4812|**2.4712**|3.0588|[106](results/106/eval.json), [110](results/110/eval.json), [114](results/114/eval.json)|
|HyperLLM · one generator|0.016 (grid edge)|2.3936|**2.3860**|3.0133|[119](results/119/eval.json), [123](results/123/eval.json), [127](results/127/eval.json)|
|Direct Transformer|0.016 (grid edge)|2.3725|**2.3637**|2.9169|[120](results/120/eval.json), [124](results/124/eval.json), [128](results/128/eval.json)|
|Direct · matched start|0.016 (grid edge)|2.3762|**2.3691**|2.8836|[121](results/121/eval.json), [125](results/125/eval.json), [129](results/129/eval.json)|

|Tuned comparison|Rates|Δ NLL|95% story interval|95% seed interval (t, df=2)|Verdict|
|---|---|---:|---|---|---|
|Tuned prompt|0.008 vs 0.016|+0.08521|[+0.08280, +0.08761]|[+0.0687, +0.1017]|Favors one generator|
|Tuned prompt vs direct|0.008 vs 0.016|+0.10754|[+0.10490, +0.11014]|[+0.0708, +0.1443]|Favors direct|
|Tuned prompt vs matched|0.008 vs 0.016|+0.10219|[+0.09952, +0.10487]|[+0.0745, +0.1299]|Favors matched direct|

Positive differences favor the comparator, as in the registered table. Selection used development stories only. The one-generator, direct and matched direct arms selected an edge of the grid. As registered, no runs were added, so those arms might improve further at other rates.

**Prespecified predictions.** H1, each primary arm selects a rate above 0.001: **holds** (direct 0.016, matched 0.016, one 0.016, two 0.008). H2, the spread of arm test NLL shrinks: **holds** (0.1752 at 0.001 → 0.1075 tuned). H3, tuned direct reaches ≤ 2.6742, half-way to the dense one-generator mean 2.4316: **holds** (tuned direct 2.3637).

**Checks.** Repeated configurations: run 82 vs 14 identical test NLL; run 146 vs 02 identical test NLL. Development and test NLL rank the 60 primary cells with [Spearman ρ](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html) = 0.998.

Static and dense arms were tuned on seed 0 only and are descriptive.

|Arm (seed 0)|Selected rate|Test NLL tuned|Test NLL at 0.001|Run|
|---|---:|---:|---:|---|
|Static · two generators|0.008|2.4772|3.0816|134|
|Static · one generator|0.016 (grid edge)|2.3737|3.0237|137|
|Dense · two generators|0.004 (grid edge)|2.3534|2.4446|144|
|Dense · one generator|0.004 (grid edge)|2.3377|2.4395|145|

**Does prompt use depend on the learning rate?** Exploratory: the swap endpoint was scheduled for every two-generator prompt fit, but the amendment registered no prediction for it. Positive values mean loss rose when each story received another story’s opening.

|Chunked 2-gen peak rate|Swap Δ NLL by seed (E11.0)|Swap pairs with higher loss, by seed|
|---:|---|---|
|0.001|+0.0015, +0.0016, +0.0025|596/1024, 626/1024, 634/1024|
|0.002|+0.0024, +0.0025, +0.0048|628/1024, 643/1024, 701/1024|
|0.004|+0.0040, +0.0042, +0.0071|689/1024, 673/1024, 719/1024|
|0.008|+0.0098, +0.0101, +0.0169|764/1024, 772/1024, 807/1024|
|0.016|+0.0564, +0.0325, +0.0589|913/1024, 845/1024, 882/1024|

|Dense 2-gen peak rate (seed 0)|Swap Δ NLL (E23.0)|Swap pairs with higher loss|
|---:|---:|---:|
|0.00025|+0.0002|524/1024|
|0.0005|+0.0002|527/1024|
|0.001|+0.0005|551/1024|
|0.002|+0.0016|653/1024|
|0.004|+0.0173|777/1024|

#### Extending the grid upward

Six arms selected the largest rate in their grid. A [second registration](reports/amendment-tuning-extension.md), written before its runs, doubled their rate once, and a second time only for arms that then selected the new rate. The two-generator arms already had a rate above their optimum and got no new runs. Runs 159, 161, 162, 164, 165, 167, 168 were not needed under the rung-2 rule.

|Arm|Added rates (dev NLL, mean)|Selected rate: grid → extended|Test NLL: grid → extended|
|---|---|---|---|
|One generator|0.032 (2.4816)|0.016 → 0.016|2.3860 → **2.3860**|
|Direct Transformer|0.032 (2.3724), 0.064 (2.9723)|0.016 → 0.032|2.3637 → **2.3654**|
|Direct · matched start|0.032 (2.3831)|0.016 → 0.016|2.3691 → **2.3691**|
|Static · one generator|0.032 (2.4770)|0.016 → 0.016|2.3737 → **2.3737**|
|Dense · two generators|0.008 (2.3535), 0.016 (2.4160)|0.004 → 0.008|2.3534 → **2.3446**|
|Dense · one generator|0.008 (2.3362), 0.016 (2.4052)|0.004 → 0.008|2.3377 → **2.3285**|

|Extended comparison|Rates|Δ NLL|95% story interval|95% seed interval (t, df=2)|Verdict|
|---|---|---:|---|---|---|
|Extended prompt|0.008 vs 0.016|+0.08521|[+0.08280, +0.08761]|[+0.0687, +0.1017]|Favors one generator|
|Extended prompt vs direct|0.008 vs 0.032|+0.10581|[+0.10318, +0.10835]|[+0.0865, +0.1251]|Favors direct|
|Extended prompt vs matched|0.008 vs 0.016|+0.10219|[+0.09952, +0.10487]|[+0.0745, +0.1299]|Favors matched direct|

**Predictions registered for the extension.** P1, all three verdicts still favor the comparator: **holds**. P2, no primary arm selects 0.064: **holds** (direct 0.032, matched 0.016, one 0.016, two 0.008). P3, both dense arms select at least 0.008: **holds** (one 0.008, two 0.008).

[Review of the extension](reports/reviews/15-extension-review.md): the rung-2 decisions, the near-tie that moved the direct model and every number traced.

![Development loss against peak learning rate for every tuned arm](docs/tuning.png)

Circles mark selections in the registered grid. Squares mark selections that moved after the extension, whose rates are shaded.

[Adversarial review of the tuning](reports/reviews/14-tuning-review.md): registration timing, selection leakage, grid edges, the run 98 retry and every number traced.

### Independent scientific audit and verification experiments

An [independent NeurIPS-style audit](reports/reviews/16-independent-audit.md) re-verified 164 checkpoints and 98 development records by SHA-256, the preregistration git chronology, FP64 finite-difference gradients and the statistical contrasts ([offline audit](results/audit/offline_audit.json)), then ran exploratory GPU verification experiments (96.1 GPU-min; [verification summary](results/audit/summary.json)). A later CPU-only [fact-check](reports/reviews/17-independent-fact-check.md) recomputed 213 published numbers from the per-story loss files with SciPy and found 0 discrepancies ([claims check](results/audit/claims_check.json)); it corrected wording that went beyond these records.

- **Previously unused validation stories (`V3`, 2,048 stories disjoint from the training, development and test sets, 196,266 targets):** in 7 of 10 re-scored contrasts both the story and seed intervals excluded 0, each favoring the comparator over the two-generator model as on the original test — e.g. registered prompt `+0.0448`, tuned prompt `+0.0875` (seed t-CI `[+0.0650, +0.1100]`), extended prompt vs direct `+0.1107`. In the other 3, the story interval excluded 0 but the seed interval did not: Extended Direct (0.032) minus Direct (0.016) `-0.0026` (seed t-CI `[-0.0201, +0.0148]`); Dense 2-gen minus Dense 1-gen (0.008) `+0.0084` (seed t-CI `[-0.0326, +0.0494]`); Dense 1-gen (0.008) minus Direct (0.016) `-0.0282` (seed t-CI `[-0.0594, +0.0029]`). Against the same pairs on the original test, point estimates moved by at most `0.0049` nats; the sign changed only for Extended Direct (0.032) minus Direct (0.016) (`+0.0017` → `-0.0026`). The registered static, per-token and dense contrasts at 0.001 were not re-scored.
- **Tuned dense prompt dependence (`V2`, lr 0.008, seeds 0–2):** swapping prompts raised dense one-generator loss on every seed (`+0.0920` to `+0.1447` nats), but dense two-generator loss by `+0.0227`, `+0.0010`, `+0.0980` on seeds 0, 1 and 2, so its prompt use depends on the seed. On seed 0, freezing the one-generator prompt raised NLL from `2.3285` to `2.3688`, removing 117% of its `0.0344`-nat advantage over direct at 0.016 (`2.3628`). Across seeds, dense one-generator (`2.3353`) was below direct at its development-selected 0.032 by `-0.0302` (seed t-CI `[-0.0581, -0.0022]`) and below direct at 0.016 by `-0.0284` (seed t-CI `[-0.0703, +0.0134]`).
- **Staged reconstruction at a higher learning rate (`V4`/`V4b`, exploratory, one fit):** Raising only Stage 3 to 0.016 on the registered Stage-2 generators still failed the +5% rule (upper bounds 06 `+5.42%`, 10 `+5.50%`). Refitting Stage 2 at 0.016 from seeds not shared with the targets (10–12) and then Stage 3 at 0.016 (seed 13) gave final perplexity changes of 02 `+0.96%` (upper `+1.02%`), 06 `+4.42%` (upper `+4.56%`), 10 `+1.35%` (upper `+1.43%`), verdict **preserved** under the +5% rule. This changed both the learning rate and the Stage-2 initialization, so it is consistent with, but does not isolate, an optimization bottleneck at 0.001.
- **Direct vs Direct · matched initialization (`V1`/`V1b`, 12 seeds):** At step 0, `Direct · matched` is `Direct`'s Gaussian draw transformed blockwise by a 32×32 orthogonal matrix with the same per-tensor scale (max FP32 error `9.1e-06` over seeds 0–2; determinant −1, a reflection, on seed 2). Across seeds 0–11, Direct − Matched averaged `+0.0200` (p = 0.0005, 12/12 positive) at lr 0.001 and `-0.0027` (p = 0.4728) at lr 0.032. On seeds 0–3 at 0.001, independently drawn `Direct` averaged `2.9014` and `Direct` transformed by a [Haar-random orthogonal matrix](https://arxiv.org/abs/math-ph/0609050) `2.9079`, against `2.9154` (Direct) and `2.8879` (Matched). After 200 steps at 0.001 the gap was already present on seeds 0–11 (`+0.0149`, t = +3.83, 10/12 positive) but not on 12 fresh seeds 100–111 (`-0.0016`, t = -0.43, 5/12 positive), so the 0.001 gap is specific to the seed set used and remains unexplained.
- **Confounders and reproducibility (`V5`):** exempting 1-D [RMSNorm](https://arxiv.org/abs/1910.07467) gains from Direct's weight decay changed NLL by `+0.0027` at lr 0.016 (story interval `[+0.0012, +0.0042]`, seed t-CI `[-0.0034, +0.0088]`) and `+0.0009` at 0.032 (seed t-CI `[-0.0155, +0.0174]`), small next to the tuned contrasts above. Retraining run `04` end to end reproduced its published test NLL within `-9.64e-05` (not bitwise: max |Δw| = `3.47e-02`).

[Compare each seed](https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/) · [Read the paper](reports/paper.pdf) · [Independent scientific audit](reports/reviews/16-independent-audit.md) · [See the same story continued by different models](#one-opening-different-continuations)

[![Animated results showing prediction loss, initialization effects and the preservation threshold](docs/evidence.gif)](https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/)

[Watch the video](https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/evidence.mp4) · [Download the MP4](docs/evidence.mp4) · [Animation](docs/evidence.gif) · [Static charts](#visual-evidence)

The animation covers the first training seed and the initialization follow-up. Use the interactive explorer to switch metrics or inspect a particular story.

**Research behind the experiments**

- **Why short stories?** We train from scratch in [PyTorch](https://pytorch.org/) on [TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories), which [Eldan and Li](https://arxiv.org/abs/2305.07759) created to test how small language models can be while still writing coherent English.
- **Can one network generate the weights of another generator?** [HyperNetworks](https://arxiv.org/abs/1609.09106) showed how one network can write another’s weights. [Lutati and Wolf](https://proceedings.mlr.press/v139/lutati21a.html) used nested generators to design antenna arrays. [Liao, Liu and Tegmark](https://arxiv.org/abs/2312.03051) used a hyperhypernetwork (their Appendix B.2.2) to generate a hypernetwork’s weights while trading accuracy against network complexity.
- **When should the weights change?** In [Learning to Control Fast-Weight Memories: An Alternative to Dynamic Recurrent Networks](https://doi.org/10.1162/neco.1992.4.1.131) (Neural Computation, 1992; [author’s page](https://people.idsia.ch/~juergen/fastweights/)), Jürgen Schmidhuber trained one network to update another’s weights as a sequence unfolds. [Irie, Schlag, Csordás and Schmidhuber](https://arxiv.org/abs/2106.06295) later reported preliminary language-modeling results for a hierarchical fast-weight model, the Delta Delta Net, which performed about the same as the ordinary Delta Net on WikiText-103. We compare fixed weights, weights generated from the opening, and weights regenerated before each new token.
- **All at once or in chunks?** [Von Oswald et al.](https://arxiv.org/abs/1906.00695) describe both ways to produce a network’s weights. We compare their prediction quality and count how many parameters each generator needs.
- **Does a reconstructed model still behave the same way?** [Schürholt et al.](https://arxiv.org/abs/2209.14733) show how a small average error can hide a poorly reconstructed layer. In [Theta: A Foundation Model of Neural Networks](https://arxiv.org/abs/2612.25075), Knyazev and colleagues train Transformers to encode and reconstruct neural network weights. The [Weight Space Labs examples](https://weightspacelabs.ai/theta/) illustrate why we check predictions alongside weight errors.

[Interactive explorer](https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/) · [Paper](reports/paper.pdf) · [Current comparisons](#live-study-record) · [Try a checkpoint](#getting-started) · [Released checkpoints](https://huggingface.co/BurnyCoder/HyperHyperLLM) · [Collection](https://huggingface.co/collections/BurnyCoder/hyperhyperllm-6b2335577d950870b34590e2)

### Project overview and conference poster

![A prompt generates a hypernetwork that generates the full Transformer](docs/architecture.svg)

![Training from text and reconstruction from frozen weights, followed by matched evaluation](docs/study-pipeline.svg)

[![Conference poster with the architecture, score table and development curves](docs/poster.png)](docs/poster.png)

### Explore the experiments

[![The main prompt comparison with controls for the three-seed mean and each individual seed](docs/overview.png)](https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/)

The earlier snapshot below shows the first four scores and how to read a paired comparison.

[![Explorer screenshot with the first four held-out scores and signed paired effects](docs/screenshot.png)](https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/)

Select an experiment in the explorer to inspect its loss curve, settings, metrics and examples. The public site shows released results. The [local dashboard](http://127.0.0.1:8765/) shows the current step, recent prompts, uncut outputs and sampled hardware activity while a job runs.

## Live study record

**82/82 trained · 82 models evaluated · 199/199 scheduled evaluations completed.** We also evaluated one additional model at a larger scale. Recorded training 593.03 min and evaluation 38.25 min. All runs used local hardware with no GPU rental fees.

**[Learning-rate tuning amendment](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/main/reports/amendment-tuning.md): 65/65 trained · 65 evaluated · 0 failed.** Recorded training 61.89 min and evaluation 7.50 min.

**[Grid extension](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/main/reports/amendment-tuning-extension.md): 17/24 trained · 7 not needed under the rung-2 rule · 0 failed.** Recorded training 18.51 min.

Sampled GPU board energy was 0.5124 kWh across 328 measured stages out of 328. This includes other GPU activity and excludes the rest of the computer. Power before a process restart may be missing.

**The model learned to continue stories.** In the main prompt comparison on the [first training seed](reports/reviews/03-comparisons.md), the two-generator model guessed 33.81% of the next tokens correctly. Its perplexity, a measure of prediction error, was 3.79% higher than with one generator. Both directly trained models scored better. The greedy examples contain repetition and incoherent phrases.

**What changed when we generated all weights in one pass?** On the first seed, the two-generator model reached 44.77% accuracy and the one-generator model reached 44.97%. The two-generator model trained 13.4 times as many parameters as the larger chunked model, which reached 43.83%. The dense generators trained 64 times as many parameters as the direct model, but they still emitted a 229,696-weight decoder of the same shape. At the registered 0.001 learning rate, swapping their prompts changed loss by at most +0.0008 nats per token, so the extra parameters were nearly static at 0.001. At tuned LR 0.008, however, the dense one-generator decoders became prompt-dependent on every seed: prompt swaps raised loss by +0.0920 to +0.1447 nats across seeds 0–2. Dense two-generator swaps varied by seed (+0.0227, +0.0010, +0.0980). Freezing the one-generator prompt on seed 0 worsened loss from 2.3285 to 2.3688, 117% of its 0.0344-nat advantage over the direct model at 0.016 (2.3628). [Equal learning-rate tuning](#does-the-ranking-survive-equal-learning-rate-tuning) showed that most of the gap came from the shared learning rate. The tuned direct model averaged 2.3637, below the dense one-generator model’s 2.4316 at the registered rate (prediction H3 held). The dense generators also preferred a higher rate. Tuned on the first seed, the one-generator dense model reached 2.3285 at 0.008, against 2.3664 for the direct model on that seed at its development-selected 0.032. [Dense comparison](reports/reviews/09-dense-and-scaling.md) · [Independent audit](reports/reviews/16-independent-audit.md)

**Starting weights mattered.** The [separate reconstruction experiment](reports/reviews/04-reconstruction.md) failed its test of preserving language quality. In a [follow-up](reports/reviews/05-initialization.md), each individual generator did best when it started with the same random numbers as its target. Moving the outer generator’s first block of starting values helped two targets and hurt the third.

### Alternative methods across three training seeds

Each row averages three fits with equal weight. Lower negative log likelihood (NLL) means the model assigned more probability to the actual next tokens. Accuracy counts correct top guesses. Parameter counts cover the weights updated by the optimizer. Training time is the mean per fit on this machine.

|Model|Runs|Mean NLL ↓|Accuracy ↑|Optimized parameters|Training min|
|---|---|---:|---:|---:|---:|
|Static · two generators|[52](results/52/eval.json), [54](results/54/eval.json), [56](results/56/eval.json)|3.0631|34.13%|237,888|0.87|
|Static · one generator|[53](results/53/eval.json), [55](results/55/eval.json), [57](results/57/eval.json)|2.9960|35.19%|233,792|0.84|
|Token · two generators|[60](results/60/eval.json), [62](results/62/eval.json), [64](results/64/eval.json)|2.9914|35.86%|279,040|75.09|
|Token · one generator|[61](results/61/eval.json), [63](results/63/eval.json), [65](results/65/eval.json)|2.9509|36.41%|274,944|63.48|
|Dense · two generators|[68](results/68/eval.json), [70](results/70/eval.json), [72](results/72/eval.json)|2.4502|44.69%|14,739,968|1.86|
|Dense · one generator|[69](results/69/eval.json), [71](results/71/eval.json), [73](results/73/eval.json)|2.4316|45.08%|14,741,696|1.63|

**Prompt conditioning** — Across 3 matched training seeds, the loss with two generators was 0.0455 nats per token higher compared with one generator (95% paired story interval +0.0435 to +0.0475). The result favors one generator. Lower loss means the model assigned more probability to the observed continuation on average. This does not measure story coherence.

|Comparison|Seeds|Δ NLL|95% paired story interval|95% seed interval (t, df=2)|Verdict|
|---|---|---:|---|---|---|
|Prompt|[0, 1, 2]|+0.04551|[+0.04350, +0.04753]|[+0.0235, +0.0675]|Favors one generator|
|Static|[0, 1, 2]|+0.06703|[+0.06504, +0.06907]|[+0.0424, +0.0916]|Favors one generator|
|Token|[0, 1, 2]|+0.04050|[+0.03826, +0.04280]|[+0.0198, +0.0612]|Favors one generator|
|Dense|[0, 1, 2]|+0.01863|[+0.01622, +0.02096]|[-0.0205, +0.0578]|Favors one generator across stories; seed interval includes 0|
|Prompt vs direct|[0, 1, 2]|+0.14186|[+0.13925, +0.14452]|[+0.0826, +0.2011]|Favors direct|
|Prompt vs matched|[0, 1, 2]|+0.17521|[+0.17245, +0.17796]|[+0.1577, +0.1927]|Favors matched direct|
|Mean across schedules|[0, 1, 2]|+0.05101|[+0.04941, +0.05261]|[+0.0348, +0.0673]|Favors one generator|

Each difference subtracts the named baseline’s loss from the two-generator loss. Positive values favor the baseline. Unless a direct model is named, the baseline has one generator. The story intervals measure uncertainty across stories conditional on the fitted models. The seed interval is a paired t-interval over the three per-seed differences, mean ± 4.303·SD/√3, so it includes variation from training [(NIST t-table)](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3672.htm). The registered verdict uses the story interval only.

[Final review](reports/reviews/11-final.md) · [Publication checks](reports/reviews/12-publication.md) · [All runs](reports/progress.md) · [Held-out analysis](results/analysis.json) · [First comparison audit](reports/reviews/03-comparisons.md) · [Experiment notes](reports/experiments/experiments.md)

### How do the models compare with controls on the first seed?

**Accuracy** measures how often the top guess is right. **Negative log likelihood (NLL)** averages the negative log probability assigned to each actual next token, a word or part of a word. **Perplexity (PPL)** is the exponential of NLL. Lower loss and perplexity are better. These scores come from the first training seed. The seed determines the initial random weights and story order. Repeating training with another seed can change the ranking.

|Model or control|Run|NLL ↓|PPL ↓|Accuracy ↑|
|---|---|---:|---:|---:|
|Two generators · prompt|[01 · E09.0](results/01/eval.json)|3.074|21.635|33.81%|
|One generator · prompt|[04 · E09.0](results/04/eval.json)|3.037|20.845|34.27%|
|Direct Transformer|[02 · E02.0](results/02/eval.json)|2.926|18.646|36.32%|
|Direct · matched initial weights|[03 · E02.0](results/03/eval.json)|2.898|18.140|36.87%|
|Two generators · static|[52 · E03.0](results/52/eval.json)|3.082|21.793|33.76%|
|One generator · static|[53 · E03.0](results/53/eval.json)|3.024|20.566|34.48%|
|Two generators · per token|[60 · E16.0](results/60/eval.json)|3.006|20.208|35.63%|
|One generator · per token|[61 · E14.0](results/61/eval.json)|2.959|19.279|36.23%|
|Larger decoder · prompt, two generators|[L01 · scale](results/L01/eval.json)|2.520|12.432|43.83%|
|Two generators · dense prompt|[68 · E21.0](results/68/eval.json)|2.445|11.526|44.77%|
|One generator · dense prompt|[69 · E22.0](results/69/eval.json)|2.439|11.467|44.97%|
|Bigram · uses the previous token|[02 · E01.0](results/02/eval.json)|3.434|31.012|22.80%|
|Untrained two-generator control|[01 · E10.0](results/01/eval.json)|7.410|1652.649|0.13%|
|Two generators · swapped prompt|[01 · E11.0](results/01/eval.json)|3.076|21.667|33.82%|
|Reconstruct A once|[15 · E05.0](results/15/eval.json)|2.926|18.652|36.32%|
|Reconstruct A twice|[18 · E06.0](results/18/eval.json)|3.057|21.271|33.67%|
|Reconstruct A once · plain squared error|[19 · E05.0](results/19/eval.json)|2.927|18.668|36.32%|

### Latency and generation diagnostics (seed 0)

Preregistered latency endpoints (`E20`/`E24`) time 32 batch-1 repetitions of 96 forced next-token steps without [KV caching](https://huggingface.co/docs/transformers/en/cache_explanation) (so static and direct models also recompute the prefix at each step). Text diagnostics summarize the 3 greedy development samples of each model in the table (9 across 3 targets for run 18).

|Run|Materialize ms|Uncached 96-tok ms|Uncached tok/s|EOS rate|Repeated 3-gram|Train 8-gram|
|---|---:|---:|---:|---:|---:|---:|
|01 · HyperHyperLLM prompt|1.74|534.7|179.5|0%|33.3%|24.0%|
|04 · HyperLLM prompt|1.15|471.2|203.7|0%|31.2%|25.8%|
|02 · Direct Transformer|0.04|480.0|200.0|0%|47.2%|22.5%|
|03 · Direct · matched|0.04|471.4|203.6|0%|27.7%|33.3%|
|15 · HN ← 02|0.42|557.6|172.2|0%|37.2%|24.7%|
|18 · HHN ← 15,16,17|7.21|603.2|159.2|0%|56.3%|6.4%|
|52 · HyperHyperLLM static|0.95|502.8|190.9|0%|36.5%|28.8%|
|60 · HyperHyperLLM token|1.28|588.3|163.2|0%|35.1%|30.3%|
|68 · HyperHyperLLM prompt dense|1.09|427.1|224.8|0%|40.1%|41.2%|
|69 · HyperLLM prompt dense|1.07|446.0|215.2|0%|24.8%|41.6%|

With a [KV cache](https://huggingface.co/docs/transformers/en/cache_explanation) whose logits match uncached decoding to `7.2e-06` (FP32, CPU; `2.4e-04` in BF16), batch-1 total latency is **538.2 ms** (178 tok/s) for direct (`02`) and **584.7 ms** (164 tok/s) for prompt two-generator (`01`), versus **939.5 ms** (102 tok/s) for per-token (`60`), which cannot reuse KV states.

### Registered reconstruction ablations (runs 19–45)

At the registered `0.001` learning rate (one seed each), 2:1 chunk compression (`chunk=64`, runs `34–38`) collapsed language predictions (`NLL 5.15` to `8.53`), while plain MSE (`23`) and wider hidden width (`33`, `w=128`) beat variance-normalized MSE (`18`) at Stage 3. One candidate explanation, not tested in isolation, is that variance normalization gives the shared `first`/`second` projections only 1.8% of the loss weight although they multiply every chunk. Rebalancing the loss per tensor at `0.001` (audit V4, one fit) gave final perplexity changes of 02 `+15.5%`, 06 `+125.1%`, 10 `+141.5%`, against 02 `+14.1%`, 06 `+433.6%`, 10 `+168.5%` for registered run `18`: lower for 2 of 3 targets.

|Run|Variant|NLL ↓|PPL ↓|Accuracy ↑|
|---|---|---:|---:|---:|
|[15](results/15/eval.json)|Stage 2 · baseline (norm. MSE, w=64, c=32, A)|2.9259|18.65|36.32%|
|[19](results/19/eval.json)|Stage 2 · plain MSE (A)|2.9268|18.67|36.32%|
|[24](results/24/eval.json)|Stage 2 · norm. MSE + cosine (A)|2.9260|18.65|36.31%|
|[29](results/29/eval.json)|Stage 2 · width=128 (A)|2.9258|18.65|36.33%|
|[34](results/34/eval.json)|Stage 2 · chunk=64 (2:1 compression, A)|5.2165|184.29|7.53%|
|[18](results/18/eval.json)|Stage 3 · baseline 3-target (norm. MSE, w=64, c=32)|3.8482|46.91|23.07%|
|[23](results/23/eval.json)|Stage 3 · plain MSE (3 targets)|3.6152|37.16|25.59%|
|[28](results/28/eval.json)|Stage 3 · norm. MSE + cosine (3 targets)|3.8207|45.63|23.21%|
|[33](results/33/eval.json)|Stage 3 · width=128 (3 targets)|3.5089|33.41|26.65%|
|[38](results/38/eval.json)|Stage 3 · chunk=64 (2:1 compression, 3 targets)|8.5308|5068.29|0.06%|
|[39](results/39/eval.json)|Stage 3 · single target A only|2.9485|19.08|35.90%|
|[40](results/40/eval.json)|Stage 3 · single target B only|4.0941|59.99|18.37%|
|[41](results/41/eval.json)|Stage 3 · single target C only|3.8099|45.14|21.00%|
|[45](results/45/eval.json)|Stage 3 · early checkpoint step 1,024|3.5009|33.15|26.23%|

Read the first-seed reviews for [reconstruction ablations](reports/reviews/06-staged-ablations.md), [static generation](reports/reviews/07-static.md), [per-token generation](reports/reviews/08-per-token.md), [dense generation and scaling](reports/reviews/09-dense-and-scaling.md), [learning rate and training duration](reports/reviews/10-sensitivity.md), and the [independent scientific audit](reports/reviews/16-independent-audit.md).

## Visual evidence

![Loss difference by seed · positive values favor one generator](docs/seed-effects.png)

![Development loss by peak learning rate · selected rate circled](docs/tuning.png)

![Development loss on the same small panel](docs/training.png)

![Reconstruction error](docs/reconstruction.png)

![First-seed held-out scores · descriptive](docs/comparison.png)

![Run 01 · weight samples](docs/maps-01.png)

![Run 18 · weight samples](docs/maps-18.png)

![Run 60 · weight samples](docs/maps-60.png)

![Run 68 · weight samples](docs/maps-68.png)

### One opening, different continuations

These are complete greedy samples on the first development story. The model picks its most likely next token each time. The recorded ending is one possible continuation. For multi-target reconstructions the example uses the first target.

<p><strong>TinyStories opening</strong><br>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</p>

<p><strong>Reference continuation</strong><br> mommy said, &quot;Let&#x27;s go to the movies!&quot;<br><br>When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;<br><br>But then something surprising</p>

### 01 · HyperHyperLLM prompt

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom told her to play with her mom. She was so excited and she didn&#x27;t know what to do.<br><br>Suddenly, she heard a big, but she was too big and she was a big, but she was too big and she was a big and she had to go. She was so excited and she couldn&#x27;t find it.<br><br>After a big, she saw a big, she saw a big, but she was too big, but she was</p>

[Full panel](results/01/eval.json) · Stopped at length limit

### 04 · HyperLLM prompt

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom said, &quot;Hello, I can&#x27;t find your room.&quot;<br><br>Her mom smiled and said, &quot;I want to play with your toys.&quot;<br><br>Her mom smiled and said, &quot;I want to play with the perf. I want to play with the pet.&quot;<br><br>Max said, &quot;I want to play with the pet.&quot;<br><br>Then, the pull of the pull and said, &quot;I want</p>

[Full panel](results/04/eval.json) · Stopped at length limit

### 02 · Direct Transformer

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom said, &quot;I&#x27;m going to play with you. I want to play with her mom and play with her. It was a big, but it was too.<br><br>Suddenly, Lily&#x27;s mom came to the park. She was so excited to see the pet and she was very happy. She was so excited to see the patch and she was very happy. She was so happy to the patch and she was very happy.<br><br>A</p>

[Full panel](results/02/eval.json) · Stopped at length limit

### 03 · Direct · matched

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom said &quot;Hello, I can&#x27;t worry, but it was too high. I&#x27;m so happy.<br><br>Suddenly, Lucy&#x27;s mom came to the park. She was so excited and she was very happy. She was so excited and she wanted to play with her. She was so excited and she wanted to play with her.<br><br>She said, &quot;I&#x27;m going to be careful. It&#x27;s a big, but it was too h</p>

[Full panel](results/03/eval.json) · Stopped at length limit

### 15 · HN ← 02

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom said, &quot;I&#x27;m going to play with you. I want to play with her mom and play with her. It was a big, but it was too.<br><br>Suddenly, Lily&#x27;s mom came to the park. She was so excited to see the pet and she was very happy. She was so excited to see the patch and she was very happy. She was so excited to see the patch and she was very happy.<br><br></p>

[Full panel](results/15/eval.json) · Stopped at length limit

### 18 · HHN ← 15,16,17

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom said, &quot;I can I have to belong, you can&#x27;t being.&quot;<br><br>John was very excited. He was so excited. He was so excited. He was so excited. He was so excited to belong. He was so excited. He was so excited. He was so excited.<br><br>John was so excited. He was so excited. He was so excited. He was so excited. He was so excited.</p>

[Full panel](results/18/eval.json) · Stopped at length limit

### 52 · HyperHyperLLM static

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom told her that she was a big, she saw a big, but she was too high.<br><br>One day, she saw a big, and she was a big, but she was too high. She was so excited and she couldn&#x27;t find it. She asked her mom, &quot;What&#x27;s that&#x27;s acccessy, but it was too high. I&#x27;m so happy and said, &quot;I&#x27;m going to do it?&quot;<br><br></p>

[Full panel](results/52/eval.json) · Stopped at length limit

### 53 · HyperLLM static

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom said, &quot;What&#x27;s myster!&quot;<br><br>Her mom smiled and said, &quot;What&#x27;s a big, I&#x27;m going to help you. I have to go to the store to go to the park. She was so excited to go to the store and the store.<br><br>Then, she saw a big, and said, &quot;I&#x27;m going to the store!&quot;<br><br>Thenglep, the creather</p>

[Full panel](results/53/eval.json) · Stopped at length limit

### 60 · HyperHyperLLM token

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom told her to her mom and said, &quot;I&#x27;m going to play with your toys.&quot;<br><br>The little girl was so excited to the mouse. She was so excited to see what it was. She was so excited to go to the mouse and she was so excited. She was so excited to go to the mouse and she was so excited.<br><br>The little girl was so excited to the mouse. She was so excited to help her. She</p>

[Full panel](results/60/eval.json) · Stopped at length limit

### 61 · HyperLLM token

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom said, &quot;Hi, I can I have a big, butterfly. Inside, she was a big, butterfly.<br><br>She was so excited to see what was a big, butterfly. She was so excited to see what was. She said, &quot;I want to play with your toys. I&#x27;m going to the park, I have to help you.&quot;<br><br>Her mom said, &quot;I want</p>

[Full panel](results/61/eval.json) · Stopped at length limit

### L01 · HyperHyperLLM prompt large

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom said she could go on a bench.<br><br>One day, Lucy went to the park with her mom. She saw a big, red ball. She asked her mom, &quot;Mommy, can I have a bench?&quot; Her mom said, &quot;Yes, I can&#x27;t get a bench. I can&#x27;t be careful.&quot;<br><br>Lucy was so excited. She asked her mom, &quot;What&#x27;s a bench, you can you</p>

[Full panel](results/L01/eval.json) · Stopped at length limit

### 68 · HyperHyperLLM prompt dense

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom said, &quot;Mommy, I want to play with it.&quot;<br><br>Lucy was so excited to see the party. She was so excited to see the party. She was so excited to see the party.<br><br>When she got to the party, she saw a big party. She was so excited! She asked her mom, &quot;Mommy, what is that?&quot;<br><br>Her mom said, &quot;Yes</p>

[Full panel](results/68/eval.json) · Stopped at length limit

### 69 · HyperLLM prompt dense

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom came to her room and said, &quot;Don&#x27;t worry, I&#x27;m going to be a piece of the room. It&#x27;s so much funny.<br><br>Lucy was very excited. She wanted to play with her mom and dad. She said, &quot;I&#x27;m sorry, I&#x27;m going to be a piece of the piece of the piece of the piece of the piece of the piece.</p>

[Full panel](results/69/eval.json) · Stopped at length limit

<details>
<summary>Additional ablations and initialization controls</summary>

### 19 · HN ← 02 mse

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom came to the park, she saw a big, and saw a big, and she was very happy.<br><br>One day, Lily saw a big, and saw a big tree. She was so excited to see what was. She wanted to play with her friends. She was so excited to see what was.<br><br>Lily was playing with her mom and said, &quot;I&#x27;m sorry, I can I have a big, but you can&#x27;t belong. I</p>

[Full panel](results/19/eval.json) · Stopped at length limit

### 74 · HN ← 02 code seed 1

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom said, &quot;I&#x27;m going to go to the park.&quot;<br><br>One day, Lily saw a big bread. She was so happy to the park to the park. She was so happy to the park to the park. She was so happy to the park, but she was too. She asked her mom if she could not find it.<br><br>After playing, she saw a big, she saw a big breet. She was so happy to</p>

[Full panel](results/74/eval.json) · Stopped at length limit

### 75 · HN ← 06 code seed 1

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom said, &quot;I&#x27;m going to be a big, but you can&#x27;t be a bag of the pield. I&#x27;m going to be a big, but it was too hard.<br><br>Then, the little girl was so excited. She wanted to play with her mom. She was so excited to see what was. She was a little girl. She was so excited to see what was.<br><br>The little girl was so excited. She asked her</p>

[Full panel](results/75/eval.json) · Stopped at length limit

### 79 · HN ← 10 code seed 2

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom came to the park, she was very excited.<br><br>Suddenly, she saw a big, a little girl named Lily. She was so excited to see what she was. She was so excited to see what she was. She was so excited to see what she was.<br><br>Lily was so excited to see what she was. She wanted to play with her mom. She was so excited. She was so excited to see what she was. She was so excited</p>

[Full panel](results/79/eval.json) · Stopped at length limit

### 80 · HHN ← 15,16,17 code roll +1

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom came to her to her. One day, Lily was a big, she saw a big box in the ground. She said, &quot;I want to play with myst!&quot;. &quot;I am a big, Lily?&quot;<br><br>Her mommy replied, &quot;I want to play with myst!&quot;, Lily replied, &quot;I want to play with my toy?&quot; I&#x27;m sad. &quot;I&#x27;m going to play with myst!&quot; I have a</p>

[Full panel](results/80/eval.json) · Stopped at length limit

### 81 · HHN ← 15,16,17 code roll +2

<p><em>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</em> →  mom said, &quot;I&#x27;m a big, it&#x27;s appycle and I want to play appopposty. It was a baking for a while, and the voice.<br><br>Suddenly, the voice and saw a big tree. It was apping and the cool. It was amazed and it was amazed. She was so excited to the pench and the p</p>

[Full panel](results/81/eval.json) · Stopped at length limit

</details>

## How the story model works

### In everyday language

Imagine giving each model the same unfinished story. One model uses the same storyteller every time. Another reads the opening and generates weights for a storyteller. HyperHyperLLM takes an extra step. Its first network generates weights for a second network, which then generates the storyteller’s weights. We compare how well each predicts the same unseen words. There are many plausible endings, so we also show the text each one writes on its own.

### What changes during learning?

A **weight** is a number that affects what a network does. A **hypernetwork** produces another network’s weights. During the main experiment, the first network reads the opening once. The storyteller uses its generated weights for the rest of that story. Prediction mistakes tell the first network how to change the weights it produces next time.

During **separate training**, we reverse the order. We train storytellers first, save their weights, then teach a different hypernetwork to reproduce each saved model. Finally, one outer generator learns to reproduce those hypernetworks using a model ID. A close match between numbers can still produce different sentences. We therefore check the predictions as well as the weights.

### Technical specification

- **Generation.** A gated recurrent unit (GRU) encodes the visible prompt. A nonlinear generator uses this representation to emit the inner generator’s complete parameter vector in parallel chunks. The inner generator maps its learned chunk codes to all the weights of a causal Transformer, including its token representations and output layer. Causal attention restricts each prediction to the preceding text. A chunk is a group of adjacent weights computed together. The [implementation](src/hyperhyperllm/model.py) binds every tensor through differentiable [functional calls](https://docs.pytorch.org/docs/stable/generated/torch.func.functional_call.html).
- **Optimization.** In the main two-generator experiment, only Network 1 owns independently optimized parameters. The language loss propagates through the decoder and both generators by end-to-end backpropagation. [AdamW](https://arxiv.org/abs/1711.05101) updates the outer parameters. The intermediate vectors receive gradients and are regenerated on the next pass. The [separate training procedure](src/hyperhyperllm/train.py) instead freezes each target and minimizes weight reconstruction error normalized by tensor variance.
- **Data.** The [loader](src/hyperhyperllm/data.py) checks the source hashes, screens for exact and near duplicates, fits byte-pair encoding on training text and creates disjoint training, development and test windows. The prompt precedes every scored target. We ignore padding, include real end markers and exclude synthetic endings at truncation. [Split commitments](results/data.json) document the exact windows.
- **Evaluation.** The [harness](src/hyperhyperllm/evaluate.py) uses the true preceding text for next-token scores and each model's own preceding predictions for the displayed greedy examples. It checks swapped prompts, frozen initializations, noise, output distributions, memory and latency. A **paired story interval** (a percentile bootstrap that resamples stories in pairs, as in [Koehn 2004, §6](https://aclanthology.org/W04-3250/); [methods review](reports/standardized-methods-review.md)) measures uncertainty from which stories are sampled with the same trained models. It excludes variation from retraining. [Statistical protocol](reports/preregistration.md) · [Analysis code](src/hyperhyperllm/analysis.py)
- **Scope.** We hold decoder size and story exposure fixed in the main comparison. Total optimized parameters, training work and the prompt pathway differ. The comparison tests this implementation of generator depth. It cannot establish that depth alone explains a difference. The [plan](reports/plan.md) gives tensor shapes, counts, objectives and stopping rules.

## What survives reconstruction?

The test asked whether each model’s perplexity would rise by at most 5%. Each row follows one trained decoder through both rounds. Intervals use the same test stories for the original and its reconstruction. [Preservation rule](reports/preregistration.md)

|Target|Original PPL|After one generator|After two|Final change [95% interval]|
|---|---:|---:|---:|---:|
|A|[18.646](results/02/eval.json)|[18.652](results/15/eval.json)|[21.271](results/18/eval.json)|+14.08% [+13.80%, +14.35%]|
|B|[18.497](results/06/eval.json)|[19.467](results/16/eval.json)|[98.700](results/18/eval.json)|+433.59% [+427.32%, +439.82%]|
|C|[18.311](results/10/eval.json)|[19.290](results/17/eval.json)|[49.168](results/18/eval.json)|+168.52% [+166.54%, +170.51%]|

The original preservation prediction was **contradicted**. These generators were trained on the known checkpoints. Results do not establish reconstruction of an unseen model. [Reconstruction review](reports/reviews/04-reconstruction.md)

## Code assignment crossover · descriptive post hoc analysis

Cells show held-out negative log likelihood (NLL) in nats per target token. For each target, subtract the mean of the other two rows from the bold cell. Negative differences favor the designated assignment. The overall difference weights the three targets equally. Paired 95% story bootstrap intervals ([paired resampling as in Koehn 2004](https://aclanthology.org/W04-3250/)) are unadjusted and conditional on these fitted models.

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

**Why repeat the fits?** The [initialization audit](results/initialization.json) found shared random draws between A and both generators. We changed the starting values while keeping the targets and initial projections fixed. This is a post hoc test of these particular draws. [Independent review](reports/reviews/05-initialization.md) · [Audit script](scripts/audit_assignment.py)

## Getting started

**What you can do here.** The command line prepares stories, trains the models, scores held-out continuations and generates text. The explorer compares predictions, weight samples, loss curves and measured costs. The local dashboard adds live progress. The reporting command rebuilds the public tables, plots, poster and paper from the saved evidence.

**What happens when you run it?** Training starts with a story opening. The outer network generates all the weights for the inner network, which in turn generates all the decoder’s weights. The decoder predicts the continuation, and the prediction error updates the outer generator. At generation time the same chain generates the decoder’s weights from your prompt. The decoder then writes one token at a time until the end marker or length limit.

Install [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/). Use Python 3.12 and a CUDA 13.2-compatible NVIDIA driver for the registered GPU setup. Small checks can run on CPU. The commands below use PowerShell. The [locked environment](uv.lock) includes PyTorch, NumPy, PyArrow, Hugging Face Tokenizers, safetensors, Matplotlib, ReportLab and pytest.

```powershell
git clone https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation.git
Set-Location HyperHyperLLM-hyperhypernetwork-for-language-generation
uv sync --frozen
```

**Generate from a released checkpoint.** Download the root, configuration and tokenizer. The root synthesizes the other networks when you run it. The default chooses the highest-probability token. For sampling, add `--temperature 0.8 --top-k 40 --sample-seed 7`.

```powershell
uv run hf download BurnyCoder/HyperHyperLLM --include "runs/01/*" --local-dir .private/export
uv run hyperhyperllm generate --folder .private/export/runs/01 --prompt "Once upon a time"
```

**Train from scratch.** From the repository root, keep these two private paths in the same session. They isolate your model and scores from the published [results](results/) in a new clone. Preparation downloads the pinned source shards and builds the tokenizer and windows. Training saves restart state. Evaluation scores held-out continuations. Generation prints the story and saves the full text in a private timestamped log.

```powershell
$env:HH_HOME = '.private/reproduction-state'
$env:HH_RESULTS = '.private/reproduction'
uv run pytest -q
uv run hyperhyperllm prepare
uv run hyperhyperllm train --run 01
uv run hyperhyperllm evaluate --run 01
uv run hyperhyperllm generate --run 01 --prompt "Once upon a time"
uv run hyperhyperllm status
```

Run `uv run hyperhyperllm dashboard` in a second terminal. Reuse both paths to resume, or choose two unused directories to start fresh. The [installation and reproduction guide](docs/guide.md) covers the optional `.env`, shared caches, staged training, dense and per-token variants, microbatching, data license and offline evidence checks.

**Rebuild the study.** In a separate clean checkout, leave the two overrides unset to read published measurements. Run `uv run hyperhyperllm report` to regenerate the README, reports, paper, charts and explorer data. This changes tracked files. The [README template](templates/README.md.in) and [rendering code](src/hyperhyperllm/readme.py) keep future releases in the same format.

## Run matrix and resources

|Order|Run IDs|What changes|
|---|---|---|
|Primary|01–04|Two generators, direct, matched direct and one generator. The matched direct model starts from the initial generated decoder.|
|Reconstruction|06, 10, 15–18|Two more trained originals, then three separate generators and a shared generator trained on their weights.|
|[Post hoc initialization checks](reports/amendment-initialization.md)|74–81|Change only the starting codes or their assignment to targets.|
|Reconstruction ablations|19–44|Change one design choice at a time, including the objective, generator width, chunk size and number of targets.|
|Alternatives|52–53, 60–61, optional L, 68–69|Static weights, per-token regeneration of both networks, an optional larger decoder and dense emission of each vector in one pass without chunk indices.|
|Delayed checks|13–14, 45, 58–59, 66–67|Vary learning rate and compare training durations.|
|Final seeds|05, 07–09, 11–12, 46–51, 54–57, 62–65, 70–73|Repeat with different starts to measure training variation.|

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|01|HyperHyperLLM prompt|0|evaluated|3.074|21.635|0.338|1.06|28.30|0.53|17.09|2.19|
|02|Direct Transformer|0|evaluated|2.926|18.646|0.363|0.81|10.23|0.15|20.14|1.78|
|03|Direct · matched|0|evaluated|2.898|18.140|0.369|0.82|11.17|0.15|18.59|1.78|
|04|HyperLLM prompt|0|evaluated|3.037|20.845|0.343|0.78|23.04|0.36|20.28|2.18|
|15|HN ← 02|0|evaluated|2.926|18.652|0.363|0.28|7.50|0.05|23.63|1.67|
|18|HHN ← 15,16,17|0|evaluated|3.848|46.910|0.231|0.45|11.87|0.07|25.05|1.67|
|52|HyperHyperLLM static|0|evaluated|3.082|21.793|0.338|0.90|12.43|0.16|21.52|1.95|
|53|HyperLLM static|0|evaluated|3.024|20.566|0.345|0.87|13.74|0.15|23.16|1.95|
|60|HyperHyperLLM token|0|evaluated|3.006|20.208|0.356|74.37|40.07|0.55|22.48|2.20|
|61|HyperLLM token|0|evaluated|2.959|19.279|0.362|69.03|23.06|0.38|22.33|2.20|
|68|HyperHyperLLM prompt dense|0|evaluated|2.445|11.526|0.448|2.01|22.44|1.04|17.62|2.22|
|69|HyperLLM prompt dense|0|evaluated|2.439|11.467|0.450|1.66|10.06|0.41|10.91|2.20|
|L01|HyperHyperLLM prompt large|0|evaluated|2.520|12.432|0.438|5.24|32.74|0.64|24.75|2.12|

GPU and CPU are sampled means. GPU activity covers the device and CPU covers the system. VRAM is the peak tensor allocation tracked by PyTorch, and RAM is peak process-tree resident memory. Accuracy here is a fraction. The [restart record](reports/reviews/02-restart.md) explains the interruption in run 03 and partial hardware coverage. No paid GPU compute. Local logs and restart checkpoints are private.

[Run matrix](reports/runs.md) · [Progress](reports/progress.md) · [Preregistration](reports/preregistration.md) · [Research plan and to-do list](reports/plan.md) · [All configurations](design.json)

## Foundations and contribution

The study tests complete nested weight generation on short stories, including matched direct and single-generator controls, paired interventions and separate weight reconstruction. It makes no priority claim for the broader idea. [Recurrent fast weight programmers](https://arxiv.org/abs/2106.06295) provide related hierarchical mechanisms. [Weight reconstruction](https://arxiv.org/abs/2209.14733), [Theta](https://arxiv.org/abs/2612.25075) and its [project page](https://weightspacelabs.ai/theta/) motivate direct checks of predictions as well as parameter error. All story models here train from scratch.

[Literature](reports/literature-review.md) · [Methods](reports/standardized-methods-review.md) · [Prior art](reports/state-of-the-art-review.md) · [Paper](reports/paper.pdf) · [Independent reviews](reports/reviews/)

## Future work

- [x] Extend the learning-rate grid above 0.016 so every primary, static, and dense arm reaches an interior optimum ([extension amendment](reports/amendment-tuning-extension.md), runs 147–170).
- [x] Re-score ten registered, tuned, extended and tuned-dense contrasts on 2,048 previously unused validation stories ([independent audit V3](reports/reviews/16-independent-audit.md)); the registered static, per-token and dense contrasts remain to be re-scored.
- [ ] Use Transformers at all three levels, preserving complete weight generation.
- [ ] Train bigger models with more data, broader tuning (including per-token arms and longer prompts), and longer contexts.
- [ ] Generalize to n full weight generators.
- [ ] Investigate other modalities (images, audio, speech, video, time series).
- [ ] Compare open-weight and frontier LLMs separately from matched training.
