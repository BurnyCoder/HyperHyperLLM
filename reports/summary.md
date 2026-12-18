# Findings

**Main prompt test. At the registered learning rate, all three neural baselines beat HyperHyperLLM on every seed.** The comparison includes one generator, a direct Transformer and a direct Transformer with matched starting weights. [Protocol](preregistration.md)

On the first seed, raising only HyperHyperLLM’s peak learning rate from 0.001 to 0.002 lowered its loss from 3.0743 to 2.7722, beating the baselines at their original 0.001 settings (exploratory, scored on test). When the four primary arms later received equal development-set learning-rate tuning, all three baselines again beat HyperHyperLLM. [Learning-rate comparison](reviews/10-sensitivity.md)

**Prompt conditioning** — Across 3 matched training seeds, the loss with two generators was 0.0455 nats per token higher compared with one generator (95% paired story interval +0.0435 to +0.0475). The result favors one generator. Lower loss means the model assigned more probability to the observed continuation on average. This does not measure story coherence.

**82/82 trained · 82 models evaluated · 199/199 scheduled evaluations completed.** We also evaluated one additional model at a larger scale. Recorded training 593.03 min and evaluation 38.25 min. All runs used local hardware with no GPU rental fees.

**[Learning-rate tuning amendment](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/main/reports/amendment-tuning.md): 65/65 trained · 65 evaluated · 0 failed.** Recorded training 61.89 min and evaluation 7.50 min.

**[Grid extension](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/main/reports/amendment-tuning-extension.md): 17/24 trained · 7 not needed under the rung-2 rule · 0 failed.** Recorded training 18.51 min.

Sampled GPU board energy was 0.5124 kWh across 328 measured stages out of 328. This includes other GPU activity and excludes the rest of the computer. Power before a process restart may be missing.

### Results across three training seeds

Each row averages three fits with equal weight. Lower negative log likelihood (NLL) means the model assigned more probability to the actual next tokens. Accuracy counts correct top guesses. Parameter counts cover the weights updated by the optimizer. Training time is the mean per fit on this machine.

|Model|Runs|Mean NLL ↓|Accuracy ↑|Optimized parameters|Training min|
|---|---|---:|---:|---:|---:|
|Prompt · two generators|[01](../results/01/eval.json), [05](../results/05/eval.json), [09](../results/09/eval.json)|3.0588|34.15%|279,040|1.02|
|Prompt · one generator|[04](../results/04/eval.json), [08](../results/08/eval.json), [12](../results/12/eval.json)|3.0133|34.94%|274,944|0.87|
|Direct|[02](../results/02/eval.json), [06](../results/06/eval.json), [10](../results/10/eval.json)|2.9169|36.47%|229,696|0.77|
|Direct · matched|[03](../results/03/eval.json), [07](../results/07/eval.json), [11](../results/11/eval.json)|2.8836|37.23%|229,696|0.82|
|Static · two generators|[52](../results/52/eval.json), [54](../results/54/eval.json), [56](../results/56/eval.json)|3.0631|34.13%|237,888|0.87|
|Static · one generator|[53](../results/53/eval.json), [55](../results/55/eval.json), [57](../results/57/eval.json)|2.9960|35.19%|233,792|0.84|
|Token · two generators|[60](../results/60/eval.json), [62](../results/62/eval.json), [64](../results/64/eval.json)|2.9914|35.86%|279,040|75.09|
|Token · one generator|[61](../results/61/eval.json), [63](../results/63/eval.json), [65](../results/65/eval.json)|2.9509|36.41%|274,944|63.48|
|Dense · two generators|[68](../results/68/eval.json), [70](../results/70/eval.json), [72](../results/72/eval.json)|2.4502|44.69%|14,739,968|1.86|
|Dense · one generator|[69](../results/69/eval.json), [71](../results/71/eval.json), [73](../results/73/eval.json)|2.4316|45.08%|14,741,696|1.63|

|Comparison|Seeds|Δ NLL|95% paired story interval|95% seed interval (t, df=2)|Verdict|
|---|---|---:|---|---|---|
|Prompt|[0, 1, 2]|+0.04551|[+0.04350, +0.04753]|[+0.0235, +0.0675]|Favors one generator|
|Static|[0, 1, 2]|+0.06703|[+0.06504, +0.06907]|[+0.0424, +0.0916]|Favors one generator|
|Token|[0, 1, 2]|+0.04050|[+0.03826, +0.04280]|[+0.0198, +0.0612]|Favors one generator|
|Dense|[0, 1, 2]|+0.01863|[+0.01622, +0.02096]|[-0.0205, +0.0578]|Favors one generator across stories; seed interval includes 0|
|Prompt vs direct|[0, 1, 2]|+0.14186|[+0.13925, +0.14452]|[+0.0826, +0.2011]|Favors direct|
|Prompt vs matched|[0, 1, 2]|+0.17521|[+0.17245, +0.17796]|[+0.1577, +0.1927]|Favors matched direct|
|Mean across schedules|[0, 1, 2]|+0.05101|[+0.04941, +0.05261]|[+0.0348, +0.0673]|Favors one generator|

Functional preservation across known checkpoints — contradicted. See the [paired estimates](../results/analysis.json).

Negative differences favor the first model. Intervals describe variation across stories conditional on the trained checkpoints. Single-seed results are preliminary. Accuracy is a fraction. GPU and CPU are sampled means. Memory is the measured peak, with VRAM from the PyTorch allocator.

### Does the ranking survive equal learning-rate tuning?

The [registered amendment](amendment-tuning.md) gives the four primary arms the same search: peak learning rates 0.001, 0.002, 0.004, 0.008, 0.016 on seeds 0–2 (static and dense arms on seed 0; token-conditioned arms were not tuned). Each arm's rate was chosen by mean NLL on 512 development stories. Test NLL was computed for every cell for transparency, as registered, but never entered the selection. **All 80 grid cells were scored; none failed.**

|Arm|Selected rate|Dev NLL (mean)|Test NLL tuned|Test NLL at 0.001|Runs|
|---|---:|---:|---:|---:|---|
|HyperHyperLLM · two generators|0.008|2.4812|**2.4712**|3.0588|[106](../results/106/eval.json), [110](../results/110/eval.json), [114](../results/114/eval.json)|
|HyperLLM · one generator|0.016 (grid edge)|2.3936|**2.3860**|3.0133|[119](../results/119/eval.json), [123](../results/123/eval.json), [127](../results/127/eval.json)|
|Direct Transformer|0.016 (grid edge)|2.3725|**2.3637**|2.9169|[120](../results/120/eval.json), [124](../results/124/eval.json), [128](../results/128/eval.json)|
|Direct · matched start|0.016 (grid edge)|2.3762|**2.3691**|2.8836|[121](../results/121/eval.json), [125](../results/125/eval.json), [129](../results/129/eval.json)|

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

Six arms selected the largest rate in their grid. A [second registration](amendment-tuning-extension.md), written before its runs, doubled their rate once, and a second time only for arms that then selected the new rate. The two-generator arms already had a rate above their optimum and got no new runs. Runs 159, 161, 162, 164, 165, 167, 168 were not needed under the rung-2 rule.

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

[Review of the extension](reviews/15-extension-review.md): the rung-2 decisions, the near-tie that moved the direct model and every number traced.

![Development loss against peak learning rate for every tuned arm](../docs/tuning.png)

Circles mark selections in the registered grid. Squares mark selections that moved after the extension, whose rates are shaded.

[Adversarial review of the tuning](reviews/14-tuning-review.md): registration timing, selection leakage, grid edges, the run 98 retry and every number traced.


[Final review and limitations](reviews/11-final.md) · [Independent scientific audit](reviews/16-independent-audit.md)

## Seed sensitivity

Signed NLL differences in nats per token. SD is the sample standard deviation of the three differences. Only the prompt depth comparison is confirmatory.

|Comparison|Seed 0|Seed 1|Seed 2|SD|Range|
|---|---:|---:|---:|---:|---:|
|Prompt|+0.03718|+0.05484|+0.04450|0.00887|+0.03718 to +0.05484|
|Static|+0.05793|+0.07757|+0.06560|0.00990|+0.05793 to +0.07757|
|Token|+0.04710|+0.04329|+0.03112|0.00835|+0.03112 to +0.04710|
|Dense|+0.00514|+0.03596|+0.01478|0.01577|+0.00514 to +0.03596|
|Prompt vs direct|+0.14867|+0.11535|+0.16155|0.02384|+0.11535 to +0.16155|
|Prompt vs matched|+0.17616|+0.16774|+0.18172|0.00704|+0.16774 to +0.18172|
|Mean across schedules|+0.04740|+0.05857|+0.04707|0.00654|+0.04707 to +0.05857|

![Individual fits and paired story intervals](../docs/seed-effects.png)

### Reconstruction repeats

Read each column down for the same original. The last column gives the geometric mean perplexity change relative to the three direct models. The registered preservation test evaluates each target separately in run 18.

|Fits|Stage|A NLL|B NLL|C NLL|Mean PPL change|
|---|---|---:|---:|---:|---:|
|[02](../results/02/eval.json), [06](../results/06/eval.json), [10](../results/10/eval.json)|Original|2.92563|2.91763|2.90750|+0.00%|
|[15](../results/15/eval.json), [16](../results/16/eval.json), [17](../results/17/eval.json)|Inner · shared start|2.92593|2.96872|2.95957|+3.51%|
|[46](../results/46/eval.json), [47](../results/47/eval.json), [48](../results/48/eval.json)|Inner · distinct starts|2.96797|2.97153|2.95332|+4.85%|
|[18](../results/18/eval.json)|Outer · original|3.05735|4.59209|3.89524|+153.78%|
|[49](../results/49/eval.json)|Outer · new inner fits|3.96335|3.86807|3.84223|+164.93%|
|[50](../results/50/eval.json)|Outer · seed 1|3.14435|4.60601|4.34764|+205.18%|
|[51](../results/51/eval.json)|Outer · seed 2|3.18819|4.95293|4.13906|+224.29%|

### Token conditioning swaps

Each story uses its partner’s prefix in the generator. Decoder input stays unchanged. Both accuracies use only positions valid for both stories. Loss is summed within each pair.

|Run|Common targets|Original accuracy|Swapped accuracy|Pairs with higher loss|
|---|---:|---:|---:|---:|
|[60](../results/60/E18.0.npz)|195,926|35.63%|14.99%|1,024 / 1,024|
|[62](../results/62/E18.0.npz)|195,926|36.27%|18.15%|1,024 / 1,024|
|[64](../results/64/E18.0.npz)|195,926|35.68%|18.35%|1,024 / 1,024|

## Code assignment crossover · descriptive post hoc analysis

Cells show held-out negative log likelihood (NLL) in nats per target token. For each target, subtract the mean of the other two rows from the bold cell. Negative differences favor the designated assignment. The overall difference weights the three targets equally. Paired 95% story bootstrap intervals ([paired resampling as in Koehn 2004](https://aclanthology.org/W04-3250/)) are unadjusted and conditional on these fitted models.

### Inner generator

The code seed matches the direct model seed on the diagonal. Initial projection weights stay fixed across rows.

Mean difference [95% interval] **-0.048312 [-0.048957, -0.047654]**.

|Assignment|Target 02|Target 06|Target 10|
|---|---:|---:|---:|
|Seed 0|**[2.925932](../results/15/E05.0.npz)**|[2.968722](../results/16/E05.0.npz)|[2.959568](../results/17/E05.0.npz)|
|Seed 1|[2.976731](../results/74/E05.0.npz)|**[2.917801](../results/75/E05.0.npz)**|[2.961569](../results/76/E05.0.npz)|
|Seed 2|[2.968039](../results/77/E05.0.npz)|[2.965345](../results/78/E05.0.npz)|**[2.911319](../results/79/E05.0.npz)**|
|Difference [95% interval]|-0.046453 [-0.047488, -0.045405]|-0.049233 [-0.050277, -0.048167]|-0.049249 [-0.050400, -0.048086]|

### Outer generator

Roll +i gives target i the original first block of codes. All three inner generators shared an initialization, so this is a block assignment contrast without a unique seed match. Target order stays fixed.

Mean difference [95% interval] **-0.074022 [-0.078560, -0.069475]**.

|Assignment|Target 15|Target 16|Target 17|
|---|---:|---:|---:|
|Roll +0|**[3.057347](../results/18/E06.0.npz)**|[4.592089](../results/18/E06.1.npz)|[3.895240](../results/18/E06.2.npz)|
|Roll +1|[3.127393](../results/80/E06.0.npz)|**[4.236461](../results/80/E06.1.npz)**|[5.064761](../results/80/E06.2.npz)|
|Roll +2|[3.190241](../results/81/E06.0.npz)|[4.728779](../results/81/E06.1.npz)|**[4.783377](../results/81/E06.2.npz)**|
|Difference [95% interval]|-0.101470 [-0.104672, -0.098297]|-0.423973 [-0.432202, -0.415629]|+0.303376 [+0.291940, +0.314776]|

**Reconstruction caveat** — A post hoc [initialization audit](../results/initialization.json) found shared starting draws between source A and the first code tables at both levels. A’s advantage cannot be attributed to model identity alone. See the [reconstruction review](reviews/04-reconstruction.md).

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

### 52 · HyperHyperLLM static

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom told her that she was a big, she saw a big, but she was too high.

One day, she saw a big, and she was a big, but she was too high. She was so excited and she couldn&#x27;t find it. She asked her mom, &quot;What&#x27;s that&#x27;s acccessy, but it was too high. I&#x27;m so happy and said, &quot;I&#x27;m going to do it?&quot;

</pre>

### 60 · HyperHyperLLM token

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom told her to her mom and said, &quot;I&#x27;m going to play with your toys.&quot;

The little girl was so excited to the mouse. She was so excited to see what it was. She was so excited to go to the mouse and she was so excited. She was so excited to go to the mouse and she was so excited.

The little girl was so excited to the mouse. She was so excited to help her. She</pre>

### 68 · HyperHyperLLM prompt dense

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said, &quot;Mommy, I want to play with it.&quot;

Lucy was so excited to see the party. She was so excited to see the party. She was so excited to see the party.

When she got to the party, she saw a big party. She was so excited! She asked her mom, &quot;Mommy, what is that?&quot;

Her mom said, &quot;Yes</pre>

### 69 · HyperLLM prompt dense

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom came to her room and said, &quot;Don&#x27;t worry, I&#x27;m going to be a piece of the room. It&#x27;s so much funny.

Lucy was very excited. She wanted to play with her mom and dad. She said, &quot;I&#x27;m sorry, I&#x27;m going to be a piece of the piece of the piece of the piece of the piece of the piece.</pre>
