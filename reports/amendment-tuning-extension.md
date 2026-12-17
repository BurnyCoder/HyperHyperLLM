# Post hoc registration · Extending the learning-rate grid upward

17 December 2026 · HyperHyperLLM · Libor “Burny” Burian · Hypercurious Lab

**Registered after the [equal learning-rate tuning](amendment-tuning.md) (runs 82–146) was analysed and before training runs 147–170.** That amendment and its verdicts stay in force. Its rule said a selection on the grid edge is reported and “no runs are added”. Everything here is a second, separately reported analysis. It does not revise H1–H3 or the tuned contrasts registered there.

## Why add this experiment?

Six of the eight tuned arms selected the largest rate in their grid ([review 14, T1](reviews/14-tuning-review.md)):
- primary: one generator, direct and matched direct, at 0.016;
- static: one generator, at 0.016;
- dense: two and one generator, at 0.004.

Their tuned losses are therefore the best inside the grid, not necessarily the best the protocol can reach. The two-generator arms (prompt and static) had interior optima: on every seed, development loss rose from 0.008 to 0.016.

Comparisons of language-model architectures are expected to give each model the same tuning effort ([Melis, Dyer and Blunsom 2018](https://arxiv.org/abs/1707.05589); [Dodge et al. 2019](https://arxiv.org/abs/1909.03004)). After the first grid, the interior arms had been searched one doubling beyond their optimum and the edge arms had not. This extension gives every edge arm the same: it keeps doubling until the grid holds at least one rate above the selected one.

**Question.** When every arm is searched one doubling beyond its development optimum, do the tuned rankings and verdicts change?

## Grid

Every setting except the peak rate is identical to the tuning amendment: starting weights, story order, schedule, optimizer, clipping and code. Run definitions are in [design.json](../design.json) under `runs` (field `extension`), with execution order under `extension`.

|Rung|Family|Arms|Seeds|Peak rate|Runs|
|---|---|---|---|---|---|
|1|Primary|one generator, direct, matched direct|0, 1, 2|0.032|147–155|
|1|Static|one generator|0|0.032|156|
|1|Dense|two generators, one generator|0|0.008|157, 158|
|2 (conditional)|Primary|one generator, direct, matched direct|0, 1, 2|0.064|159–167|
|2 (conditional)|Static|one generator|0|0.064|168|
|2 (conditional)|Dense|two generators, one generator|0|0.016|169, 170|

**Rung 2 rule.** After rung 1, apply the registered selection rule to each extended arm using all of its rates so far. If the arm selects its rung-1 rate, train its rung-2 runs. Otherwise its rung-2 runs are not trained, and they are reported as “not needed”. No further rungs are added. An arm that selects a rung-2 rate is reported as at the grid edge. The two-generator primary and static arms get no new runs, because their grids already contain a rate above their optimum.

The rule is implemented in `analysis.needed` and applied by the driver ([`release.extend`](../src/hyperhyperllm/release.py)) before each rung-2 run.

## Selection and analysis

These are unchanged from the [tuning amendment](amendment-tuning.md#selection-rule-development-stories-only):
- development-only selection over the arm’s full extended grid;
- the +∞ rule and ties to the lower rate;
- the same paired story bootstrap (10,000 resamples, PCG64 seed 20261217) and decision rule;
- the seed-level t-interval with t(0.975, 2) = 4.303.

The extended contrasts pair each seed’s two-generator fit at its selected rate (still 0.008) with the comparator at its extended selection. Static and dense rows remain seed-0 and descriptive.

## Predictions and falsification

These are written before any extension run exists.

- **P1 · The tuned verdicts survive the wider grid.** All three extended contrasts (two generators vs one generator, vs direct and vs matched direct) still contradict lower NLL with two generators under the registered decision rule. Falsified if any becomes inconclusive or reverses.
- **P2 · The optimum is near.** No primary arm selects 0.064. Falsified if any primary arm selects 0.064.
- **P3 · The dense arms are still under-stepped.** Both dense arms select a rate of at least 0.008. Falsified if either selects 0.004 or lower.

The repeat checks of the tuning amendment are not repeated here. Training has been bit-for-bit reproducible on this machine ([review 14](reviews/14-tuning-review.md#3-registered-results)).

## Budget and stopping

The cap is **45 GPU-minutes**, counted as in the tuning amendment, in a separate ledger (`logs/extension-budget.json`). The order is rung 1 then rung 2, and within each rung primary, then static, then dense. Once the cap is reached the driver starts no new run, and unfinished cells stay pending.

Forecast from the tuning grid's recorded times:
- Rung 1: about 1.2 minutes per primary or static fit and about 2.3 minutes per dense fit, about 17 GPU-minutes in total.
- Rung 2: at most another 17 GPU-minutes.

Everything runs on the same RTX 5070 Laptop GPU. Results are published to GitHub and Hugging Face after each rate rung.

## Limitations stated in advance

- **This is sequential and post hoc.** Whether to extend was decided after seeing which arms sat on the edge. The rule for how far to extend is fixed here.
- **The test set is not fresh.** The author has seen the tuning amendment's test results.
- **One extra doubling at most.** An optimum between two rungs can be missed. Static and dense remain single-seed.
