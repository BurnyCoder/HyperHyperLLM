# Post hoc registration · Equal learning-rate tuning

17 December 2026 · HyperHyperLLM · Libor “Burny” Burian · Hypercurious Lab

**Registered after all 82 original runs were scored and before training runs 82–146.** The [original preregistration](preregistration.md), [initialization amendment](amendment-initialization.md), [run ledger](runs.md), checkpoints and verdicts stay in force. This amendment adds one question and keeps its answer separate from the registered result. The registered verdict, “two generators had higher loss than one at peak learning rate 0.001”, is not revised by anything below.

## Why add this experiment?

Every registered arm used the same peak learning rate, 0.001. The earlier [sensitivity runs](reviews/10-sensitivity.md) changed the rate only for the two-generator models. On seed 0 the prompt model’s held-out loss fell from 3.4220 at 0.0005 to 3.0743 at 0.001 and to 2.7722 at 0.002. That 0.30-nat change is about six times the registered effect (+0.0455 nats per token), and the loss was still falling at the largest rate tried. Adam scales each coordinate’s step by its own gradient history, so its effective step size depends on how the weights are parameterized ([Kingma and Ba 2015, §2.1](https://arxiv.org/abs/1412.6980)). One shared rate can therefore favor one parameterization over another. Comparisons between language-model architectures are expected to give each model the same tuning effort ([Melis, Dyer and Blunsom 2018](https://arxiv.org/abs/1707.05589); [Dodge et al. 2019](https://arxiv.org/abs/1909.03004); [Lones 2021, “Do evaluate models fairly”](https://arxiv.org/abs/2108.02497)).

**Question.** Does the ranking of the four prompt-comparison arms survive when each arm gets the same learning-rate search and the rate is chosen on development stories only?

## Grid

Only the peak learning rate changes. Everything else matches the registered fits: the same starting weights for each seed, story order, 2,048 updates of 32 stories, 5% linear warm-up then cosine decay to zero, AdamW (β = 0.9, 0.999; ε = 1e−8; weight decay 0.01), gradient-norm clipping at one, and the [same code](../src/hyperhyperllm/train.py). A test in [tests/test_tuning.py](../tests/test_tuning.py) checks that every tuning cell starts from the same tensors as the registered fit of that arm and seed.

|Family|Arms|Seeds|Peak rates|Runs|Role|
|---|---|---|---|---|---|
|Primary|Two generators (prompt), one generator (prompt), direct, matched direct|0, 1, 2|0.001 (registered runs 01–12), 0.002, 0.004, 0.008, 0.016|82–129|Confirmatory under this amendment|
|Static|Two generators, one generator|0|0.001 (52, 53), 0.002, 0.004, 0.008, 0.016|130–137|Descriptive|
|Dense|Two generators, one generator|0|0.00025, 0.0005, 0.001 (68, 69), 0.002, 0.004|138–145|Descriptive|
|Repeat checks|Run 82 repeats [run 14](../results/14/eval.json). Run 146 repeats [run 02](../results/02/eval.json)|0|0.002, 0.001|82, 146|Reproducibility|

The doubling grid extends the earlier sensitivity runs. The dense grid starts lower for the following reason. The dense one-generator root emits raw decoder values W·h, where h is an RMS-normalized 64-dimensional vector, and each decoder weight equals its fixed scale times that raw value. If every coordinate of W moves by about α in a step, one decoder weight can move by up to scale · α · ‖h‖₁ ≤ 0.125 · α · 64. That is eight times the step of a directly trained weight at the same rate. The bound is approximate because Adam’s per-coordinate step is only approximately bounded by α (Kingma and Ba 2015, §2.1). The dense arms may therefore prefer lower rates. The 0.0005 runs 13, 58 and 66 and the 0.002 runs 14, 59 and 67 were trained only for the two-generator arms. They stay in the earlier sensitivity analysis and are not grid cells. The exact definitions are in [design.json](../design.json) under `runs` and the execution order under `tuning`.

The cells run in order of rate rung, then seed, then arm. Run 82 goes first and run 146 second, so any drift in code or hardware shows up before most of the compute is spent.

## Selection rule (development stories only)

For each arm, take the final checkpoint of each seed and score its primary endpoint on all **512 development stories**. Use the registered masks: the first 32 tokens are context, positions 32–127 are scored, real end markers count and padding does not. Average the token-weighted negative log-likelihood (NLL) over seeds. Pick the rate with the lowest seed mean.

- A fit that stops with a nonfinite gradient or loss, makes no development improvement, or crashes twice counts as **+∞** for that rate.
- Ties within 1e−4 nats go to the lower rate.
- If the chosen rate is the smallest or largest in the grid, it is reported as **at the grid edge**. No runs are added.
- Test scores are computed for every cell for transparency. They never enter the selection.

The rule is implemented in [`analysis.select` and `analysis.tuning`](../src/hyperhyperllm/analysis.py), and the development scores in [`evaluate.development`](../src/hyperhyperllm/evaluate.py).

## Endpoints and analysis

**Primary tuned endpoint.** Two-generator test NLL at its selected rate minus one-generator test NLL at its own selected rate. Pair the fits by seed, sum each story’s loss differences, divide by valid targets and average over seeds 0, 1 and 2. Use the registered paired story bootstrap: 10,000 resamples of the 2,048 test stories with replacement, NumPy PCG64 seed 20261217, percentile 95% interval. A wholly negative interval supports lower NLL with two generators, a wholly positive one contradicts it, and anything else is inconclusive.

**Secondary endpoints.** The same contrast against the tuned direct model and against the tuned matched direct model. For every contrast, also report a **seed-level paired t-interval** over the three per-seed differences: mean ± t(0.975, 2) · SD / √3, with t(0.975, 2) = 4.303 ([NIST/SEMATECH table](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3672.htm)). The story interval holds the fitted models fixed. The seed interval reflects retraining, but three seeds make it wide.

**Descriptive outputs.** Development and test NLL for every cell. The Spearman rank correlation between development and test NLL across completed primary cells. Static and dense selections are on seed 0 only and carry no verdict.

## Predictions and falsification

These are written before any tuning cell exists.

- **H1 · The registered rate was too low for every arm.** Each primary arm selects a peak rate above 0.001. Falsified for any arm that selects 0.001.
- **H2 · Tuning shrinks the differences between arms.** The spread of the four arm means in test NLL (largest minus smallest) is smaller at the selected rates than at 0.001, where it is 0.1752. Falsified if the tuned spread is equal or larger.
- **H3 · The dense advantage is mostly optimization.** The tuned direct Transformer’s mean test NLL closes at least half the gap between the registered direct model (2.9169) and the registered dense one-generator model (2.4316), reaching at most 2.6743. Falsified if it stays above 2.6743. Both reference means are read from the saved evaluations in [`analysis.tuning`](../src/hyperhyperllm/analysis.py), not typed in.
- **No directional prediction for the primary tuned endpoint.** It is reported under the original decision rule, whatever its sign.
- **Repeat checks.** Runs 82 and 146 reproduce the test NLL of runs 14 and 02 within 0.005 nats. A larger difference is reported as code or hardware drift and limits every cross-version comparison.

## Budget and stopping

The cap is **120 GPU-minutes**, counted as the wall-clock time of the train, evaluate and development-scoring processes in [`release.tune`](../src/hyperhyperllm/release.py). Development scoring of the 16 registered grid fits comes first. The driver starts no new run once the cap is reached. Because the order is primary, then static, then dense, the dense cells are dropped first and the static cells second. Within the primary grid, the 0.016 rung is last. Unfinished cells stay pending and are reported as such.

Forecast from recorded times: about 1.3 minutes per chunked or direct fit including evaluation (49 fits, about 64 minutes), about 1.3 minutes per static fit (about 10 minutes) and about 2.4 minutes per dense fit (about 19 minutes). The total is about 93 GPU-minutes on the same RTX 5070 Laptop GPU. No GPU rental is planned.

Results are published to GitHub and Hugging Face after each rate rung rather than after every stage. The per-stage queue would add roughly an hour of regeneration and upload time. Divergence is a result and is not retried. Any other failure is retried once. Every attempt is kept in `results/<id>/failure.json`.

## Limitations stated in advance

- **The test set is not fresh.** The 2,048 test stories were already used in the registered analysis and the earlier sensitivity runs. Selection here reads development stories only, but the person writing this amendment has seen test results for the two-generator arms.
- **Few seeds and a coarse grid.** Three seeds per primary cell. A doubling grid can miss an optimum between two rungs. Static and dense use a single seed.
- **Not everything is tuned.** Token-conditioned arms (more than 60 minutes per fit) are not tuned. Their registered conclusions stay tied to the 0.001 rate. Other settings, such as warm-up, weight decay, update count and batch size, keep their registered values.
- **Story intervals are conditional.** They describe variation over test stories for the fitted models and do not account for selecting rates or for multiple comparisons.

## Erratum (18 December 2026)

Added after registration by the [CPU-only fact-check](reviews/17-independent-fact-check.md); nothing above is changed. The motivation cites [Kingma and Ba 2015, §2.1](https://arxiv.org/abs/1412.6980) for “its effective step size depends on how the weights are parameterized”. Section 2.1 states only that Adam’s effective step in parameter space is approximately bounded by the step size α (the paper’s abstract adds that updates are invariant to diagonal rescaling of the gradients). The dependence on parameterization is our inference from that bound: a bounded step on each optimized coordinate moves the generated decoder weights by different amounts under different parameterizations. The [standardized methods review](standardized-methods-review.md#tune-every-compared-model-equally) states it this way. The amendment’s question, design and decision rules are unaffected.
