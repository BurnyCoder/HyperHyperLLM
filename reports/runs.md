# Experiment ledger

**17 December 2026 amendment** — Insert [74–81](amendment-initialization.md) between 18 and 19 to investigate a shared-initialization confound observed in 15–18. The amended schedule contains 81 mandatory training runs and 199 evaluations, plus the optional scale run. The [amendment's resource table](amendment-initialization.md#run-matrix-and-resource-forecast) gives the additional costs. The original order and estimates below are preserved for reference. [Current progress](progress.md) covers the amended order.

**17 December 2026 tuning amendment.** Runs [82–146](amendment-tuning.md) run after all 82 original runs. **Status: all 65 tuning runs trained and scored on the local GPU within the 120-minute cap. One transient checkpoint-write error (run 98) was retried and resumed. No fit diverged.** Selections, tuned contrasts and measured times are in [progress](progress.md#does-the-ranking-survive-equal-learning-rate-tuning), and the [tuning review](reviews/14-tuning-review.md) checks them. They give the primary, static and dense arms a learning-rate search on development stories (token-conditioned arms were not tuned): primary arms at 0.002, 0.004, 0.008 and 0.016 for seeds 0–2 (82–129), static at seed 0 (130–137), dense at 0.00025, 0.0005, 0.002 and 0.004 for seed 0 (138–145), and run 146 repeats run 02. The forecast is about 93 GPU-minutes on the local RTX 5070 Laptop GPU, with a hard cap of 120. Each cell scores only its primary endpoint, plus the generator-input swap for two-generator prompt models, and also scores the 512 development stories. The original order below does not change.

**17 December 2026 grid extension.** Runs [147–170](amendment-tuning-extension.md) extend the six edge arms upward by one or two doublings (primary one generator, direct and matched direct to 0.032 then 0.064 on seeds 0–2; static one generator to 0.032 then 0.064; dense two and one generator to 0.008 then 0.016 on seed 0). Rung-2 runs (159–170) train only for arms that select their rung-1 rate. Cap: 45 GPU-minutes in a separate ledger. **Status: complete.** All 12 rung-1 runs and the 5 required rung-2 runs (160, 163, 166, 169, 170) trained and scored in 27.9 of 45 GPU-minutes; the other 7 rung-2 runs were not needed. No failures. Results: [progress](progress.md#extending-the-grid-upward); checks: [review 15](reviews/15-extension-review.md).

Each ID is permanent. Read the queue in [the machine-readable design](../design.json) from left to right. L is one optional larger run, priority L01, L02, L03. All entries pending at registration. Estimates are unmeasured, assume serial local GPU execution and no charges for rented compute. Actuals appear in [progress](progress.md). CPU is the fraction of all logical cores, GPU activity is device-wide, memory additional. All runs use [these training budgets, splits, definitions and stopping rules](preregistration.md). The design contains original estimates for later comparison.

## Training order

01 → 02 → 03 → 04 → 06 → 10 → 15 → 16 → 17 → 18 → 19 → 20 → 21 → 22 → 23 → 24 → 25 → 26 → 27 → 28 → 29 → 30 → 31 → 32 → 33 → 34 → 35 → 36 → 37 → 38 → 39 → 40 → 41 → 42 → 43 → 44 → 52 → 53 → 60 → 61 → L → 68 → 69 → 13 → 14 → 45 → 58 → 59 → 66 → 67 → 05 → 07 → 08 → 09 → 11 → 12 → 46 → 47 → 48 → 49 → 50 → 51 → 54 → 55 → 56 → 57 → 62 → 63 → 64 → 65 → 70 → 71 → 72 → 73

The first 42 mandatory runs test methods and their controls. The following seven test learning rate and duration. The final 24 test training-seed variation (initialization and, for language models, data order). Runs 06 and 10 supply weights early. The initial 12 h target is 01 followed by short comparisons. One week total. Preserve checkpoint 1024 without doing duration analyses early.

## Individual training runs

Levels count generators. Staged level one reconstructs a frozen LM, level two reconstructs the listed hypernetworks. Defaults are 32-value chunks, hidden 64, normalized MSE and final checkpoints. All language runs use a 32-token prompt and up to 96 continuation targets. L estimates include evaluation.

|ID|Method|Levels|Seed|LR|Change or targets|Minutes|Hours|GPU %|VRAM GiB|CPU %|RAM GiB|
|--|--|--:|--:|--:|--|--:|--:|--:|--:|--:|--:|
|01|prompt|2|0|0.001|reference|3–9|0.05–0.15|30–95|2–4|6–19|2–5|
|02|direct|0|0|0.001|reference|1–4|0.02–0.07|10–65|1–2|6–19|1.5–4|
|03|direct|0|0|0.001|matched true|1–4|0.02–0.07|10–65|1–2|6–19|1.5–4|
|04|prompt|1|0|0.001|reference|2–6|0.03–0.10|25–90|1.5–3|6–19|2–4|
|05|prompt|2|1|0.001|reference|3–9|0.05–0.15|30–95|2–4|6–19|2–5|
|06|direct|0|1|0.001|reference|1–4|0.02–0.07|10–65|1–2|6–19|1.5–4|
|07|direct|0|1|0.001|matched true|1–4|0.02–0.07|10–65|1–2|6–19|1.5–4|
|08|prompt|1|1|0.001|reference|2–6|0.03–0.10|25–90|1.5–3|6–19|2–4|
|09|prompt|2|2|0.001|reference|3–9|0.05–0.15|30–95|2–4|6–19|2–5|
|10|direct|0|2|0.001|reference|1–4|0.02–0.07|10–65|1–2|6–19|1.5–4|
|11|direct|0|2|0.001|matched true|1–4|0.02–0.07|10–65|1–2|6–19|1.5–4|
|12|prompt|1|2|0.001|reference|2–6|0.03–0.10|25–90|1.5–3|6–19|2–4|
|13|prompt|2|0|0.0005|reference|3–9|0.05–0.15|30–95|2–4|6–19|2–5|
|14|prompt|2|0|0.002|reference|3–9|0.05–0.15|30–95|2–4|6–19|2–5|
|15|staged|1|0|0.001|parents 02|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|16|staged|1|0|0.001|parents 06|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|17|staged|1|0|0.001|parents 10|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|18|staged|2|0|0.001|parents 15,16,17|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|19|staged|1|0|0.001|parents 02, loss mse|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|20|staged|1|0|0.001|parents 06, loss mse|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|21|staged|1|0|0.001|parents 10, loss mse|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|22|staged|2|0|0.001|parents 19,20,21|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|23|staged|2|0|0.001|parents 15,16,17, loss mse|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|24|staged|1|0|0.001|parents 02, loss cosine|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|25|staged|1|0|0.001|parents 06, loss cosine|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|26|staged|1|0|0.001|parents 10, loss cosine|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|27|staged|2|0|0.001|parents 24,25,26|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|28|staged|2|0|0.001|parents 15,16,17, loss cosine|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|29|staged|1|0|0.001|parents 02, hidden 128|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|30|staged|1|0|0.001|parents 06, hidden 128|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|31|staged|1|0|0.001|parents 10, hidden 128|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|32|staged|2|0|0.001|parents 29,30,31|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|33|staged|2|0|0.001|parents 15,16,17, hidden 128|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|34|staged|1|0|0.001|parents 02, chunk 64|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|35|staged|1|0|0.001|parents 06, chunk 64|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|36|staged|1|0|0.001|parents 10, chunk 64|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|37|staged|2|0|0.001|parents 34,35,36|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|38|staged|2|0|0.001|parents 15,16,17, chunk 64|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|39|staged|2|0|0.001|parents 15|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|40|staged|2|0|0.001|parents 16|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|41|staged|2|0|0.001|parents 17|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|42|staged|2|0|0.001|parents 15,16|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|43|staged|2|0|0.001|parents 15,17|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|44|staged|2|0|0.001|parents 16,17|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|45|staged|2|0|0.001|parents 15,16,17, source_step 1024|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|46|staged|1|10|0.001|parents 02|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|47|staged|1|11|0.001|parents 06|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|48|staged|1|12|0.001|parents 10|1–3|0.02–0.05|10–70|1–2|6–19|1.5–3|
|49|staged|2|0|0.001|parents 46,47,48|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|50|staged|2|1|0.001|parents 15,16,17|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|51|staged|2|2|0.001|parents 15,16,17|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|52|static|2|0|0.001|reference|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|53|static|1|0|0.001|reference|1–4|0.02–0.07|10–65|1–2|6–19|1.5–4|
|54|static|2|1|0.001|reference|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|55|static|1|1|0.001|reference|1–4|0.02–0.07|10–65|1–2|6–19|1.5–4|
|56|static|2|2|0.001|reference|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|57|static|1|2|0.001|reference|1–4|0.02–0.07|10–65|1–2|6–19|1.5–4|
|58|static|2|0|0.0005|reference|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|59|static|2|0|0.002|reference|1–5|0.02–0.08|15–80|1–2.5|6–19|1.5–4|
|60|token|2|0|0.001|reference|50–300|0.83–5.00|45–100|2–4.5|6–25|2–5|
|61|token|1|0|0.001|reference|35–180|0.58–3.00|40–100|1.5–3.5|6–25|2–5|
|62|token|2|1|0.001|reference|50–300|0.83–5.00|45–100|2–4.5|6–25|2–5|
|63|token|1|1|0.001|reference|35–180|0.58–3.00|40–100|1.5–3.5|6–25|2–5|
|64|token|2|2|0.001|reference|50–300|0.83–5.00|45–100|2–4.5|6–25|2–5|
|65|token|1|2|0.001|reference|35–180|0.58–3.00|40–100|1.5–3.5|6–25|2–5|
|66|token|2|0|0.0005|reference|50–300|0.83–5.00|45–100|2–4.5|6–25|2–5|
|67|token|2|0|0.002|reference|50–300|0.83–5.00|45–100|2–4.5|6–25|2–5|
|68|prompt|2|0|0.001|generator dense|3–15|0.05–0.25|40–95|2–4.5|6–25|2–5|
|69|prompt|1|0|0.001|generator dense|2–8|0.03–0.13|25–90|1.5–3.5|6–25|2–5|
|70|prompt|2|1|0.001|generator dense|3–15|0.05–0.25|40–95|2–4.5|6–25|2–5|
|71|prompt|1|1|0.001|generator dense|2–8|0.03–0.13|25–90|1.5–3.5|6–25|2–5|
|72|prompt|2|2|0.001|generator dense|3–15|0.05–0.25|40–95|2–4.5|6–25|2–5|
|73|prompt|1|2|0.001|generator dense|2–8|0.03–0.13|25–90|1.5–3.5|6–25|2–5|
|L01|prompt|2|0|0.001|large true|5–25|0.08–0.42|40–100|2.5–5|6–25|2–6|
|L02|static|2|0|0.001|large true|3–10|0.05–0.17|20–85|1.5–3|6–19|2–5|
|L03|token|2|0|0.001|large true|220–1320|3.67–22.00|50–100|2.5–5|6–25|2–6|

## Evaluation and inference

Run each associated endpoint after its model. Defer all additional seed evaluations and learning-rate and checkpoint-duration contrasts to their assigned phases. Counts are individual model or target configurations, excluding routine development monitoring.

|ID|Evaluation|Count|Profile|Minutes total|
|---|---|---:|---|---:|
|E01|Smoothed bigram by stream|3|E0|1.5–6|
|E02|Direct controls|6|E1|3–12|
|E03|Static|8|E1|4–16|
|E04|Frozen direct and static|12|E1|6–24|
|E05|Reconstructed decoders including three early|21|E1|10.5–42|
|E06|Twice generated including three early|51|E1|25.5–102|
|E07|Random HN and HHN|6|E1|3–12|
|E08|Static noise at both stages|6|E1|3–12|
|E09|Prompt|8|E2|8–24|
|E10|Frozen prompt|6|E2|6–18|
|E11|Prompt swap|3|E2|3–9|
|E12|Freeze token at prompt|3|E2|3–9|
|E13|Prompt noise|6|E2|6–18|
|E14|Token one|3|E3|3–21|
|E15|Frozen token one|3|E3|3–21|
|E16|Token two|5|E4|10–60|
|E17|Frozen token two|3|E4|6–36|
|E18|Token swap|3|E4|6–36|
|E19|Token noise|6|E4|12–72|
|E20|Latency for eight reference language and six reconstructed models|14|E5|7–28|
|E21|Dense two|3|E2|3–9|
|E22|Dense one|3|E2|3–9|
|E23|Dense swap|3|E2|3–9|
|E24|Dense latency|2|E5|1–4|

|Profile|Minutes each|Hours each|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---:|---:|---:|---:|---:|---:|
|E0|0.5–2|0.008–0.033|0|0|6–50|1–4|
|E1|0.5–2|0.008–0.033|10–75|1–2|6–19|1.5–4|
|E2|1–3|0.017–0.050|15–90|1–3|6–19|2–4|
|E3|1–7|0.017–0.117|30–100|1.5–3|6–25|2–5|
|E4|2–12|0.033–0.20|35–100|2–4|6–25|2–5|
|E5|0.5–2|0.008–0.033|10–100|1–4|6–25|2–5|

Training 442–2,382 min, standalone evaluation 139.5–609 min, preparation and diagnostics 20–105 min, analysis 5–30 min. Total 606.5–3,126 min (10.11–52.10 h), plus optional scale, engineering, publication and review.
