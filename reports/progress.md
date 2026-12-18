# Progress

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

## Measured resources

|Stage|Runs|Minutes|Mean GPU %|Tensor peak GiB|Device peak GiB|Mean CPU %|Process RAM peak GiB|
|---|---:|---:|---:|---:|---:|---:|---:|
|train|164|673.44|4.0–42.0|0.041–1.043|1.967–6.509|8.0–62.7|1.667–2.217|
|eval|164|47.66|0.2–49.1|0.066–0.375|1.876–5.142|7.2–65.3|1.441–2.713|

Ranges span completed runs. GPU activity and device memory include other workloads. CPU is system-wide. Tensor peaks include allocations tracked by PyTorch. Recorded seconds omit environment startup, publication, review and discarded work. For an interrupted stage, the hardware measurements can cover only the latest process.

## Remaining mandatory runs in order

No mandatory runs remaining

[Run definitions and forecasts](runs.md) · [Real-time local progress](http://127.0.0.1:8765/)

## Individual results

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|01|HyperHyperLLM prompt|0|evaluated|3.074|21.635|0.338|1.06|28.30|0.53|17.09|2.19|
|02|Direct Transformer|0|evaluated|2.926|18.646|0.363|0.81|10.23|0.15|20.14|1.78|
|03|Direct · matched|0|evaluated|2.898|18.140|0.369|0.82|11.17|0.15|18.59|1.78|
|04|HyperLLM prompt|0|evaluated|3.037|20.845|0.343|0.78|23.04|0.36|20.28|2.18|
|05|HyperHyperLLM prompt|1|evaluated|3.033|20.759|0.347|1.05|28.55|0.53|23.62|2.18|
|06|Direct Transformer|1|evaluated|2.918|18.497|0.364|0.70|9.82|0.15|18.99|1.78|
|07|Direct · matched|1|evaluated|2.865|17.553|0.376|0.83|7.12|0.15|20.77|1.78|
|08|HyperLLM prompt|1|evaluated|2.978|19.651|0.358|0.93|18.66|0.36|21.51|2.18|
|09|HyperHyperLLM prompt|2|evaluated|3.069|21.522|0.339|0.95|28.33|0.53|19.32|2.18|
|10|Direct Transformer|2|evaluated|2.908|18.311|0.367|0.78|12.16|0.15|23.90|1.78|
|11|Direct · matched|2|evaluated|2.887|17.945|0.372|0.82|7.23|0.15|19.58|1.78|
|12|HyperLLM prompt|2|evaluated|3.025|20.585|0.348|0.90|18.86|0.36|19.49|2.18|
|13|HyperHyperLLM prompt LR 0.0005|0|evaluated|3.422|30.630|0.286|0.82|36.96|0.53|17.35|2.18|
|14|HyperHyperLLM prompt LR 0.002|0|evaluated|2.772|15.994|0.389|0.79|36.44|0.53|14.98|2.18|
|15|HN ← 02|0|evaluated|2.926|18.652|0.363|0.28|7.50|0.05|23.63|1.67|
|16|HN ← 06|0|evaluated|2.969|19.467|0.353|0.40|10.62|0.05|22.95|1.67|
|17|HN ← 10|0|evaluated|2.960|19.290|0.356|0.36|11.00|0.05|26.02|1.67|
|18|HHN ← 15,16,17|0|evaluated|3.848|46.910|0.231|0.45|11.87|0.07|25.05|1.67|
|19|HN ← 02 mse|0|evaluated|2.927|18.668|0.363|0.31|12.45|0.05|32.87|1.70|
|20|HN ← 06 mse|0|evaluated|2.978|19.648|0.353|0.33|10.09|0.05|23.55|1.70|
|21|HN ← 10 mse|0|evaluated|2.970|19.488|0.353|0.33|8.82|0.05|16.90|1.70|
|22|HHN ← 19,20,21|0|evaluated|3.560|35.165|0.260|0.42|12.14|0.07|21.80|1.67|
|23|HHN ← 15,16,17 mse|0|evaluated|3.615|37.159|0.256|0.40|10.08|0.07|30.28|1.70|
|24|HN ← 02 cosine|0|evaluated|2.926|18.652|0.363|0.53|12.59|0.05|33.26|1.86|
|25|HN ← 06 cosine|0|evaluated|2.965|19.392|0.353|0.39|6.69|0.05|21.09|1.86|
|26|HN ← 10 cosine|0|evaluated|2.954|19.179|0.358|0.49|9.56|0.05|40.30|1.86|
|27|HHN ← 24,25,26|0|evaluated|3.845|46.774|0.228|0.34|9.50|0.07|19.95|1.67|
|28|HHN ← 15,16,17 cosine|0|evaluated|3.821|45.634|0.232|0.44|9.14|0.07|24.44|1.86|
|29|HN ← 02 width 128|0|evaluated|2.926|18.649|0.363|0.27|5.67|0.05|14.96|1.67|
|30|HN ← 06 width 128|0|evaluated|2.934|18.804|0.360|0.31|7.36|0.05|29.73|1.67|
|31|HN ← 10 width 128|0|evaluated|2.925|18.639|0.364|0.25|5.56|0.05|12.67|1.67|
|32|HHN ← 29,30,31|0|evaluated|4.099|60.278|0.209|0.32|5.73|0.07|11.24|1.67|
|33|HHN ← 15,16,17 width 128|0|evaluated|3.509|33.413|0.267|0.32|9.73|0.08|10.92|1.67|
|34|HN ← 02 chunk 64|0|evaluated|5.217|184.289|0.075|0.25|4.67|0.04|12.98|1.67|
|35|HN ← 06 chunk 64|0|evaluated|5.152|172.727|0.073|0.29|4.00|0.04|17.95|1.67|
|36|HN ← 10 chunk 64|0|evaluated|5.401|221.735|0.068|0.31|7.18|0.04|24.61|1.67|
|37|HHN ← 34,35,36|0|evaluated|5.937|378.738|0.046|0.29|5.60|0.05|19.40|1.67|
|38|HHN ← 15,16,17 chunk 64|0|evaluated|8.531|5068.290|0.001|0.28|7.30|0.05|18.56|1.67|
|39|HHN ← 15|0|evaluated|2.949|19.078|0.359|0.33|9.09|0.05|24.62|1.67|
|40|HHN ← 16|0|evaluated|4.094|59.988|0.184|0.25|5.89|0.05|14.90|1.67|
|41|HHN ← 17|0|evaluated|3.810|45.145|0.210|0.31|11.18|0.05|26.53|1.67|
|42|HHN ← 15,16|0|evaluated|3.199|24.506|0.318|0.29|10.00|0.06|21.94|1.67|
|43|HHN ← 15,17|0|evaluated|3.116|22.553|0.327|0.30|9.40|0.06|18.25|1.67|
|44|HHN ← 16,17|0|evaluated|4.437|84.528|0.151|0.29|9.80|0.06|16.79|1.67|
|45|HHN ← 15,16,17 early|0|evaluated|3.501|33.145|0.262|0.30|7.80|0.07|11.85|1.67|
|46|HN ← 02|10|evaluated|2.968|19.452|0.355|0.29|4.10|0.05|17.49|1.67|
|47|HN ← 06|11|evaluated|2.972|19.522|0.352|0.30|4.40|0.05|22.88|1.67|
|48|HN ← 10|12|evaluated|2.953|19.169|0.357|0.29|5.00|0.05|19.05|1.67|
|49|HHN ← 46,47,48|0|evaluated|3.891|48.970|0.212|0.43|10.86|0.07|22.14|1.67|
|50|HHN ← 15,16,17|1|evaluated|4.033|56.411|0.208|0.43|12.14|0.07|25.71|1.67|
|51|HHN ← 15,16,17|2|evaluated|4.093|59.943|0.206|0.36|7.08|0.07|17.29|1.67|
|52|HyperHyperLLM static|0|evaluated|3.082|21.793|0.338|0.90|12.43|0.16|21.52|1.95|
|53|HyperLLM static|0|evaluated|3.024|20.566|0.345|0.87|13.74|0.15|23.16|1.95|
|54|HyperHyperLLM static|1|evaluated|3.037|20.837|0.347|0.93|7.24|0.16|20.53|1.95|
|55|HyperLLM static|1|evaluated|2.959|19.282|0.361|0.89|6.71|0.15|20.18|1.95|
|56|HyperHyperLLM static|2|evaluated|3.071|21.560|0.339|0.78|8.68|0.16|15.40|1.95|
|57|HyperLLM static|2|evaluated|3.005|20.191|0.350|0.76|7.79|0.15|16.57|1.95|
|58|HyperHyperLLM static LR 0.0005|0|evaluated|3.411|30.306|0.288|0.69|9.23|0.16|15.61|1.95|
|59|HyperHyperLLM static LR 0.002|0|evaluated|2.780|16.125|0.387|0.69|9.77|0.16|15.31|1.95|
|60|HyperHyperLLM token|0|evaluated|3.006|20.208|0.356|74.37|40.07|0.55|22.48|2.20|
|61|HyperLLM token|0|evaluated|2.959|19.279|0.362|69.03|23.06|0.38|22.33|2.20|
|62|HyperHyperLLM token|1|evaluated|2.970|19.490|0.363|86.11|30.84|0.55|13.73|2.20|
|63|HyperLLM token|1|evaluated|2.927|18.665|0.369|61.33|24.88|0.38|15.42|2.20|
|64|HyperHyperLLM token|2|evaluated|2.998|20.049|0.357|64.79|41.26|0.55|15.15|2.21|
|65|HyperLLM token|2|evaluated|2.967|19.435|0.361|60.08|25.22|0.38|15.25|2.20|
|66|HyperHyperLLM token LR 0.0005|0|evaluated|3.343|28.305|0.306|63.65|42.02|0.55|17.13|2.20|
|67|HyperHyperLLM token LR 0.002|0|evaluated|2.731|15.346|0.400|63.98|42.00|0.55|16.72|2.21|
|68|HyperHyperLLM prompt dense|0|evaluated|2.445|11.526|0.448|2.01|22.44|1.04|17.62|2.22|
|69|HyperLLM prompt dense|0|evaluated|2.439|11.467|0.450|1.66|10.06|0.41|10.91|2.20|
|70|HyperHyperLLM prompt dense|1|evaluated|2.462|11.725|0.445|1.81|26.87|1.04|7.96|2.21|
|71|HyperLLM prompt dense|1|evaluated|2.426|11.311|0.453|1.60|12.92|0.41|8.03|2.20|
|72|HyperHyperLLM prompt dense|2|evaluated|2.444|11.522|0.448|1.74|23.62|1.04|8.38|2.21|
|73|HyperLLM prompt dense|2|evaluated|2.429|11.353|0.450|1.64|12.84|0.41|14.75|2.20|
|74|HN ← 02 code seed 1|0|evaluated|2.977|19.624|0.351|0.38|10.46|0.05|19.29|1.67|
|75|HN ← 06 code seed 1|0|evaluated|2.918|18.501|0.364|0.35|11.58|0.05|33.04|1.67|
|76|HN ← 10 code seed 1|0|evaluated|2.962|19.328|0.354|0.31|10.18|0.05|20.79|1.67|
|77|HN ← 02 code seed 2|0|evaluated|2.968|19.454|0.354|0.31|10.55|0.05|23.04|1.67|
|78|HN ← 06 code seed 2|0|evaluated|2.965|19.401|0.354|0.32|10.45|0.05|23.99|1.67|
|79|HN ← 10 code seed 2|0|evaluated|2.911|18.381|0.366|0.35|10.58|0.05|18.28|1.67|
|80|HHN ← 15,16,17 code roll +1|0|evaluated|4.143|62.983|0.208|0.43|12.36|0.07|18.57|1.67|
|81|HHN ← 15,16,17 code roll +2|0|evaluated|4.234|69.002|0.190|0.44|12.53|0.07|24.21|1.67|
|L01|HyperHyperLLM prompt large|0|evaluated|2.520|12.432|0.438|5.24|32.74|0.64|24.75|2.12|
|L02|HyperHyperLLM static large|0|not selected|—|—|—|—|—|—|—|—|
|L03|HyperHyperLLM token large|0|not selected|—|—|—|—|—|—|—|—|
|82|HyperHyperLLM prompt LR 0.002 · repeat of 14|0|evaluated|2.772|15.994|0.389|0.92|29.48|0.53|16.72|2.15|
|83|HyperLLM prompt LR 0.002|0|evaluated|2.718|15.150|0.399|0.82|20.92|0.36|17.32|2.15|
|84|Direct Transformer LR 0.002|0|evaluated|2.661|14.313|0.410|0.78|7.52|0.15|21.09|1.75|
|85|Direct · matched LR 0.002|0|evaluated|2.659|14.276|0.408|0.79|7.40|0.15|21.06|1.75|
|86|HyperHyperLLM prompt LR 0.002|1|evaluated|2.755|15.728|0.393|0.93|30.52|0.53|22.13|2.15|
|87|HyperLLM prompt LR 0.002|1|evaluated|2.691|14.740|0.408|0.84|20.31|0.36|18.96|2.15|
|88|Direct Transformer LR 0.002|1|evaluated|2.670|14.436|0.407|0.78|7.58|0.15|20.49|1.75|
|89|Direct · matched LR 0.002|1|evaluated|2.641|14.026|0.413|0.71|8.73|0.15|18.45|1.75|
|90|HyperHyperLLM prompt LR 0.002|2|evaluated|2.767|15.906|0.391|0.97|30.67|0.53|23.73|2.15|
|91|HyperLLM prompt LR 0.002|2|evaluated|2.722|15.210|0.399|0.79|23.36|0.36|20.26|2.15|
|92|Direct Transformer LR 0.002|2|evaluated|2.655|14.227|0.411|0.75|8.09|0.15|17.74|1.75|
|93|Direct · matched LR 0.002|2|evaluated|2.643|14.057|0.413|0.70|8.36|0.15|17.14|1.75|
|94|HyperHyperLLM prompt LR 0.004|0|evaluated|2.546|12.752|0.429|0.88|32.39|0.53|17.50|2.15|
|95|HyperLLM prompt LR 0.004|0|evaluated|2.488|12.038|0.441|0.83|19.58|0.36|22.18|2.15|
|96|Direct Transformer LR 0.004|0|evaluated|2.486|12.010|0.439|0.68|8.05|0.15|17.56|1.75|
|97|Direct · matched LR 0.004|0|evaluated|2.482|11.968|0.440|0.76|7.92|0.15|21.55|1.75|
|98|HyperHyperLLM prompt LR 0.004|1|evaluated|2.556|12.887|0.428|0.87|26.44|0.53|16.11|2.15|
|99|HyperLLM prompt LR 0.004|1|evaluated|2.505|12.248|0.438|0.84|20.54|0.36|20.48|2.15|
|100|Direct Transformer LR 0.004|1|evaluated|2.468|11.793|0.443|0.73|7.87|0.15|20.95|1.75|
|101|Direct · matched LR 0.004|1|evaluated|2.486|12.013|0.440|0.65|8.62|0.15|15.61|1.75|
|102|HyperHyperLLM prompt LR 0.004|2|evaluated|2.557|12.901|0.426|0.92|31.83|0.53|27.04|2.15|
|103|HyperLLM prompt LR 0.004|2|evaluated|2.514|12.360|0.437|0.89|21.04|0.36|27.41|2.15|
|104|Direct Transformer LR 0.004|2|evaluated|2.486|12.011|0.441|0.69|9.14|0.15|20.17|1.75|
|105|Direct · matched LR 0.004|2|evaluated|2.485|12.004|0.441|0.68|9.29|0.15|18.42|1.75|
|106|HyperHyperLLM prompt LR 0.008|0|evaluated|2.471|11.837|0.442|0.89|35.39|0.53|24.13|2.15|
|107|HyperLLM prompt LR 0.008|0|evaluated|2.390|10.919|0.458|0.72|23.43|0.36|18.57|2.15|
|108|Direct Transformer LR 0.008|0|evaluated|2.399|11.010|0.455|0.73|9.22|0.15|23.28|1.75|
|109|Direct · matched LR 0.008|0|evaluated|2.392|10.930|0.455|0.87|6.96|0.15|16.21|1.75|
|110|HyperHyperLLM prompt LR 0.008|1|evaluated|2.473|11.861|0.440|0.88|35.71|0.53|22.71|2.15|
|111|HyperLLM prompt LR 0.008|1|evaluated|2.401|11.039|0.454|0.87|21.26|0.36|21.77|2.15|
|112|Direct Transformer LR 0.008|1|evaluated|2.381|10.815|0.458|0.65|9.57|0.15|18.18|1.75|
|113|Direct · matched LR 0.008|1|evaluated|2.397|10.995|0.455|0.70|10.86|0.15|19.85|1.75|
|114|HyperHyperLLM prompt LR 0.008|2|evaluated|2.469|11.814|0.442|0.90|35.86|0.53|20.31|2.15|
|115|HyperLLM prompt LR 0.008|2|evaluated|2.393|10.947|0.457|0.83|21.77|0.36|25.02|2.15|
|116|Direct Transformer LR 0.008|2|evaluated|2.397|10.990|0.454|0.71|9.45|0.15|20.98|1.75|
|117|Direct · matched LR 0.008|2|evaluated|2.389|10.899|0.456|0.73|10.70|0.15|23.98|1.75|
|118|HyperHyperLLM prompt LR 0.016|0|evaluated|2.539|12.661|0.427|1.02|30.50|0.53|32.87|2.15|
|119|HyperLLM prompt LR 0.016|0|evaluated|2.388|10.895|0.455|0.97|19.93|0.36|31.72|2.15|
|120|Direct Transformer LR 0.016|0|evaluated|2.363|10.621|0.461|1.04|8.44|0.15|44.21|1.75|
|121|Direct · matched LR 0.016|0|evaluated|2.356|10.551|0.461|0.92|8.86|0.15|32.02|1.75|
|122|HyperHyperLLM prompt LR 0.016|1|evaluated|2.525|12.496|0.429|0.96|33.13|0.53|21.23|2.15|
|123|HyperLLM prompt LR 0.016|1|evaluated|2.381|10.811|0.458|0.81|22.20|0.36|18.55|2.15|
|124|Direct Transformer LR 0.016|1|evaluated|2.351|10.500|0.462|0.81|9.52|0.15|25.34|1.75|
|125|Direct · matched LR 0.016|1|evaluated|2.378|10.781|0.459|0.74|9.78|0.15|19.13|1.75|
|126|HyperHyperLLM prompt LR 0.016|2|evaluated|2.534|12.605|0.429|0.96|33.57|0.53|21.01|2.15|
|127|HyperLLM prompt LR 0.016|2|evaluated|2.389|10.905|0.456|0.83|23.50|0.36|20.08|2.15|
|128|Direct Transformer LR 0.016|2|evaluated|2.377|10.772|0.457|0.82|9.27|0.15|25.59|1.75|
|129|Direct · matched LR 0.016|2|evaluated|2.373|10.732|0.458|0.90|9.70|0.15|28.43|1.75|
|130|HyperHyperLLM static LR 0.002|0|evaluated|2.780|16.125|0.387|1.05|14.66|0.16|41.12|1.92|
|131|HyperLLM static LR 0.002|0|evaluated|2.721|15.191|0.399|0.96|8.93|0.15|34.93|1.92|
|132|HyperHyperLLM static LR 0.004|0|evaluated|2.541|12.690|0.430|1.06|9.00|0.16|49.37|1.92|
|133|HyperLLM static LR 0.004|0|evaluated|2.489|12.044|0.440|1.04|8.12|0.15|62.73|1.92|
|134|HyperHyperLLM static LR 0.008|0|evaluated|2.477|11.908|0.441|1.06|8.12|0.16|33.77|1.92|
|135|HyperLLM static LR 0.008|0|evaluated|2.391|10.924|0.456|0.82|9.88|0.15|20.95|1.92|
|136|HyperHyperLLM static LR 0.016|0|evaluated|2.555|12.866|0.424|0.91|8.93|0.16|28.86|1.92|
|137|HyperLLM static LR 0.016|0|evaluated|2.374|10.737|0.459|0.95|9.10|0.15|26.72|1.92|
|138|HyperHyperLLM prompt dense LR 0.00025|0|evaluated|2.886|17.915|0.369|1.96|25.15|1.04|30.08|2.18|
|139|HyperLLM prompt dense LR 0.00025|0|evaluated|2.828|16.907|0.378|1.72|12.19|0.41|29.73|2.17|
|140|HyperHyperLLM prompt dense LR 0.0005|0|evaluated|2.589|13.323|0.421|1.84|24.00|1.04|26.00|2.18|
|141|HyperLLM prompt dense LR 0.0005|0|evaluated|2.571|13.079|0.426|1.56|14.47|0.41|18.77|2.17|
|142|HyperHyperLLM prompt dense LR 0.002|0|evaluated|2.385|10.858|0.460|1.80|24.24|1.04|21.05|2.18|
|143|HyperLLM prompt dense LR 0.002|0|evaluated|2.385|10.857|0.458|1.62|14.24|0.41|18.74|2.17|
|144|HyperHyperLLM prompt dense LR 0.004|0|evaluated|2.353|10.521|0.465|1.76|24.17|1.04|21.14|2.18|
|145|HyperLLM prompt dense LR 0.004|0|evaluated|2.338|10.358|0.467|1.58|13.38|0.41|23.80|2.17|
|146|Direct Transformer · repeat of 02|0|evaluated|2.926|18.646|0.363|0.77|8.00|0.15|17.78|1.75|
|147|HyperLLM prompt LR 0.032|0|evaluated|2.469|11.810|0.440|1.02|17.91|0.36|34.08|2.14|
|148|Direct Transformer LR 0.032|0|evaluated|2.366|10.659|0.460|0.99|13.42|0.15|52.17|1.75|
|149|Direct · matched LR 0.032|0|evaluated|2.377|10.768|0.457|0.95|15.10|0.15|47.89|1.75|
|150|HyperLLM prompt LR 0.032|1|evaluated|2.478|11.913|0.439|0.98|20.27|0.36|28.89|2.15|
|151|Direct Transformer LR 0.032|1|evaluated|2.359|10.583|0.460|0.87|10.07|0.15|38.48|1.75|
|152|Direct · matched LR 0.032|1|evaluated|2.373|10.726|0.460|0.94|17.14|0.15|33.14|1.75|
|153|HyperLLM prompt LR 0.032|2|evaluated|2.471|11.833|0.440|0.98|24.20|0.36|28.62|2.15|
|154|Direct Transformer LR 0.032|2|evaluated|2.371|10.704|0.458|0.77|9.79|0.15|25.95|1.75|
|155|Direct · matched LR 0.032|2|evaluated|2.384|10.850|0.456|0.76|9.62|0.15|22.77|1.75|
|156|HyperLLM static LR 0.032|0|evaluated|2.466|11.771|0.441|0.87|7.48|0.15|28.44|1.92|
|157|HyperHyperLLM prompt dense LR 0.008|0|evaluated|2.345|10.429|0.465|1.77|26.09|1.04|20.44|2.18|
|158|HyperLLM prompt dense LR 0.008|0|evaluated|2.328|10.262|0.467|1.73|15.52|0.41|34.60|2.17|
|159|HyperLLM prompt LR 0.064|0|not needed|—|—|—|—|—|—|—|—|
|160|Direct Transformer LR 0.064|0|evaluated|2.843|17.162|0.358|0.77|7.38|0.15|17.67|1.75|
|161|Direct · matched LR 0.064|0|not needed|—|—|—|—|—|—|—|—|
|162|HyperLLM prompt LR 0.064|1|not needed|—|—|—|—|—|—|—|—|
|163|Direct Transformer LR 0.064|1|evaluated|3.029|20.679|0.318|0.79|7.44|0.15|22.70|1.75|
|164|Direct · matched LR 0.064|1|not needed|—|—|—|—|—|—|—|—|
|165|HyperLLM prompt LR 0.064|2|not needed|—|—|—|—|—|—|—|—|
|166|Direct Transformer LR 0.064|2|evaluated|3.018|20.460|0.326|0.79|7.28|0.15|22.46|1.75|
|167|Direct · matched LR 0.064|2|not needed|—|—|—|—|—|—|—|—|
|168|HyperLLM static LR 0.064|0|not needed|—|—|—|—|—|—|—|—|
|169|HyperHyperLLM prompt dense LR 0.016|0|evaluated|2.403|11.054|0.451|1.83|20.46|1.04|11.84|2.18|
|170|HyperLLM prompt dense LR 0.016|0|evaluated|2.399|11.016|0.454|1.70|11.40|0.41|21.13|2.17|
