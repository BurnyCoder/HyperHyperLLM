# Review 15: upward grid extension (runs 147–170)

**Date:** 17 December 2026 · **Scope:** the [extension amendment](../amendment-tuning-extension.md), runs 147–170, `analysis.needed/extend/extension`, `release.extend`, and the extension text in the README, paper §4.3, figure, explorer and model card · **Stance:** adversarial pass after the extension finished.

Numbers come from [`results/analysis.json`](../../results/analysis.json) (`tuning_extension`) and the per-run files in [`results/`](../../results/). Times are UTC.

## 1. Did the run follow the registration?

| Check | Evidence | Verdict |
|---|---|---|
| Registered before any extension run | Registration commit `61fedc8` at 19:00:04. Merged to main (`5bbfe2e`) at 19:00:30. Driver ledger started 19:00:42. First extension fit (run 147) began 19:02:28. | Yes |
| Rung-2 rule applied as written | 5 runs trained (160, 163, 166, 169, 170) and 7 skipped (159, 161, 162, 164, 165, 167, 168). The driver logged `not needed` for each skip. `analysis.needed` gives the same decisions when recomputed from the saved development scores. | Yes |
| Selection used development stories only | Same `select()` as the tuning amendment, over each arm's full extended grid. | Yes |
| Failures and divergence | No `failure.json` in runs 147–170, and no nonfinite loss. | None |
| Budget | 1,674 s charged of the 2,700 s cap (`logs/extension-budget.json`). Forecast was about 34 minutes worst case; actual was 27.9. | Within cap |

**Process note.** When a rung-2 run is skipped, the loop `continue`s past the per-rung publish step. So the primary 0.064 results (runs 160, 163, 166) were not published on their own. They went out with the dense 0.016 publish (commit `1d272e8`). Nothing was lost, but the "publish after each rung" schedule was not met for that one rung.

## 2. Results

| Arm | Added rates (dev NLL mean) | Selected rate: grid → extended | Test NLL: grid → extended |
|---|---|---|---|
| One generator (3 seeds) | 0.032 (2.4816) | 0.016 → 0.016 | 2.3860 → 2.3860 |
| Direct (3 seeds) | 0.032 (2.3724), 0.064 (2.9723) | 0.016 → **0.032** | 2.3637 → 2.3654 |
| Matched direct (3 seeds) | 0.032 (2.3831) | 0.016 → 0.016 | 2.3691 → 2.3691 |
| Static one generator (seed 0) | 0.032 (2.4770) | 0.016 → 0.016 | 2.3737 → 2.3737 |
| Dense two generators (seed 0) | 0.008 (2.3535), 0.016 (2.4160) | 0.004 → **0.008** | 2.3534 → 2.3446 |
| Dense one generator (seed 0) | 0.008 (2.3362), 0.016 (2.4052) | 0.004 → **0.008** | 2.3377 → 2.3285 |

Every arm now has an interior optimum.

| Extended contrast (two generators at 0.008) | Δ NLL | 95% story interval | 95% seed interval |
|---|---:|---|---|
| vs one generator (0.016) | +0.0852 | [+0.0828, +0.0876] | [+0.0687, +0.1017] |
| vs direct (0.032) | +0.1058 | [+0.1032, +0.1083] | [+0.0865, +0.1251] |
| vs matched direct (0.016) | +0.1022 | [+0.0995, +0.1049] | [+0.0745, +0.1299] |

- **P1 holds.** All three contrasts still favor the comparator.
- **P2 holds.** No primary arm selected 0.064.
- **P3 holds.** Both dense arms selected 0.008.

The extension changed no verdict from the tuning amendment. It removed the grid-edge caveat ([review 14, T1](14-tuning-review.md#t1-most-selections-sit-on-the-grid-edge-moderate)).

## 3. Findings

### X1. The direct arm moved on a practical tie (minor; disclosed)

Direct's development mean was 2.372534 at 0.016 and 2.372393 at 0.032. The margin of 0.000141 nats is just above the registered 1e-4 tie threshold, so the rule picked 0.032 and triggered the 0.064 rung.

On test stories the order is the reverse. The mean was 2.3637 at 0.016 and 2.3654 at 0.032, with seeds disagreeing: 2.3628/2.3664, 2.3514/2.3592 and 2.3769/2.3706. This is the only arm in either grid where the development-selected rate differs from the test-best rate. Across the 72 primary cells, development and test still rank with Spearman ρ = 0.998.

The rule was applied as registered. The tie threshold is a convention, and this case sits at its boundary. The move only changes the direct contrast's comparator rate. That contrast went from +0.1075 to +0.1058, and its verdict did not change.

### X2. The remaining dense advantage is small and single-seed (minor)

On seed 0, with both arms at interior optima, dense one generator scored 2.3285 and direct (0.032) scored 2.3664: a gap of 0.038 nats. At the shared rate the gap was 0.486 on seed 0, so tuning removed about 92% of it. The remaining 0.038 is one seed with no interval. It is not evidence that dense generation helps.

### X3. Dense prompt use also grows with the rate (exploratory; not registered)

The dense two-generator swap endpoint (E23) changes with the rate:

| Rate | Swap Δ NLL | Pairs with higher loss |
|---:|---:|---|
| 0.001 | +0.0005 | 551 of 1,024 |
| 0.004 | +0.0173 | 777 of 1,024 |
| 0.008 (selected) | +0.0227 | 805 of 1,024 |
| 0.016 | +0.0999 | 936 of 1,024 |

This is the same pattern as the chunked two-generator models ([review 14, T3](14-tuning-review.md#t3-prompt-use-grows-with-the-learning-rate-exploratory-not-registered)). How much a model uses its prompt depends on the step size it was trained with. The table is computed on test stories, so it is exploratory.

### X4. The test set is still not fresh (pre-existing)

As in review 14, selection used development stories only. The person who registered the extension had seen the tuning amendment's test results.

## 4. Reward-hacking and tracing checks

- **No test-based decisions.** The rung-2 rule reads only `dev.json`. In the one case where test and development disagree (X1), a test-based choice would have given direct its lower test loss (2.3637) and widened the direct contrast. The registered rule chose the rate that slightly narrows it, and the rule was not changed.
- **Verdicts are computed.** `analysis.extension()` computes P1–P3 and leaves them empty until every rung-2 decision is made.
- **Generated text.** The extension text in the README, paper §4.3, explorer and card is produced from `tuning_extension` by [`reporting.extension_section`](../../src/hyperhyperllm/reporting.py), [`paper._extension/_extension_reading`](../../src/hyperhyperllm/paper.py) and [`readme._plain_extension/_dense_tuning`](../../src/hyperhyperllm/readme.py).
- **Tests.** [`tests/test_tuning.py`](../../tests/test_tuning.py) covers the extension grid, identical starting weights and the rung-2 rule. [`tests/test_audit.py`](../../tests/test_audit.py) covers the extension section.

## 5. Plan check after publication

I checked every step and verification item of the audit and tuning plan against main.

- **Independent recomputation.** [`scripts/recompute_tuning.py`](../../scripts/recompute_tuning.py) reads only `design.json` and the per-story score files. It does not use `analysis.py`. It recomputes:
  - every selection in both grids, from the raw development scores;
  - the three tuned and the three extended contrasts, using the story bootstrap and the seed t-interval.

  Every selection matches `results/analysis.json`. Every interval matches exactly; before the t-constant fix below, they differed by up to 1.4e-12. The audit script [`scripts/audit_independent.py`](../../scripts/audit_independent.py) still reproduces F3, F5 and F6.
- **Fixed: F6 was missing from the paper.** The README stated that direct and matched direct differ by 0.020–0.052 nats on every seed from starting weights alone. The paper's discussion did not. It now says so.
- **Fixed: the paper's H3 sentence could mislead after the extension.** It compared tuned direct (2.3637) with dense at the shared rate (2.4316). It now adds that with both tuned, dense stayed 0.038 lower on seed 0 (X2). The discussion also cites Section 4.3, and the AI statement covers both tuning amendments.
- **Fixed: the t quantile constant.** The code used 4.302652729911275. The exact value for 2 degrees of freedom, from the closed-form t CDF, is 4.3026527297495. The difference is 1.6e-10, and both round to the registered 4.303. The code now uses the closed form, and a test checks it against the CDF. No reported digit changed.
- **Confirmed:**
  - No file was deleted since before the audit.
  - Every extension checkpoint is on Hugging Face (`runs/147` … `runs/170`).
  - The per-run notes exist for runs 147–170.

## 6. Recommendation

The extension was registered before it ran and was executed by its rule within budget. All three registered predictions held. Every arm now has an interior development optimum. The tuned ranking (direct ≈ matched direct < one generator < two generators in test NLL) and every verdict are unchanged.

Remaining limitations:
- One seed for static and dense.
- Only the peak rate was tuned.
- A test set that is not fresh.
- Untuned per-token arms.
