# Observations by experiment

[Methods and rationale](../standardized-methods-review.md)

## Lessons from the independent audit (17 December 2026)

These are hand-written. Each lesson links to the evidence. The [audit review](../reviews/13-independent-audit.md) has the full argument, and [`scripts/audit_independent.py`](../../scripts/audit_independent.py) recomputes every number.

- **A shared learning rate is not a neutral control.** The two-generator model gained 0.302 nats from doubling its rate, 6.6 times the registered depth effect. Adam normalizes gradient scale per parameter ([Kingma and Ba, §2.1](https://arxiv.org/abs/1412.6980)), but it does not remove the effect of reparameterization. Arms that place the same decoder behind different generators therefore take different effective steps. Lesson: tune each compared arm equally on development data ([Melis et al.](https://arxiv.org/abs/1707.05589)) before ranking architectures. We registered this as the [tuning amendment](../amendment-tuning.md).
- **Check that conditioning is used before interpreting a conditioning comparison.** At the registered 0.001 rate, prompt swaps moved loss by at most +0.0025 nats per token, and per-token swaps by +1.43 or more. At that rate the prompt-conditioned arms behaved like static decoders (prompt use grew at tuned rates; see below). Reporting only the per-token swap made the prompt arms look context-dependent. Lesson: report every swap control next to the claim it qualifies.
- **Optimized parameter count is not model capacity.** The dense generators train 64 times as many parameters as the direct model, but they emit a decoder of the same size, and at 0.001 their predictions barely changed when the prompt was swapped (at the tuned 0.008 the dense one-generator model became prompt-dependent on every seed; `V2` below). Lesson: count the parameters of the function that makes the predictions, and treat extra generator parameters as a reparameterization unless an intervention shows otherwise.
- **Story intervals and seed intervals answer different questions.** The registered bootstrap holds the fitted models fixed. With about 196,000 scored tokens it is very narrow. A seed-level t-interval showed that the dense contrast is not established across seeds. Lesson: report both whenever the claim is about methods rather than about particular checkpoints.
- **Initialization draws alone can move loss by as much as an architectural change (revised after `V1`/`V1b`).** Two direct models with the same per-tensor scale differed by 0.020–0.052 nats per token on seeds 0–2 at `lr = 0.001`. Our [independent verification](../reviews/16-independent-audit.md) showed that `Direct · matched` has no extra weight structure: its step-0 draw is `Direct`'s draw transformed blockwise by a 32×32 orthogonal matrix ($w_m = \mu + \sigma \odot (Z M)$, $M \in O(32)$, max FP32 error `9.1e-6`; determinant −1, a reflection, on seed 2), so both have the same isotropic Gaussian distribution ($w_m \stackrel{d}{=} w_d$). Across 12 paired seeds at `lr = 0.032` the gap vanished (`-0.0027`, p = 0.473). After 200 steps at `0.001` the gap was already present on seeds `0–11` (`+0.0149`, `10/12`) but not on 12 fresh seeds `100–111` (`-0.0016`, `5/12`), so it is specific to the seeds used ([fact-check](../reviews/17-independent-fact-check.md)). Lesson: treat individual initialization draws as a confounder whenever arms start from different weights, without attributing random-draw variance to hidden initialization structure.
- **Route behavior by property, not by run number.** Endpoint routing keyed on `id ≥ 68` would have mis-scored any later chunked run. Lesson: key code paths on the configuration field that defines them (`generator == "dense"`).

## Lessons from the equal learning-rate tuning (17 December 2026)

These are hand-written. The [tuning review](../reviews/14-tuning-review.md) has the evidence, and [`scripts/tuning_review.py`](../../scripts/tuning_review.py) prints every number.

- **Equal tuning can widen a gap as well as close it.** We expected tuning to shrink the differences between arms, and it did shrink the spread (0.175 → 0.108). The two-generator deficit against one generator still grew, from +0.046 to +0.085 nats per token. Lesson: register the tuning comparison without a directional prediction for the contrast you care about.
- **A per-step bound can point the wrong way.** A fixed-hidden-vector bound suggested the dense models were over-stepped at 0.001, so we added lower dense rates. Instead, every arm, dense included, improved up to the largest rate tested. The bound also omitted the encoder's updates, as an automated review pointed out. Lesson: treat an optimization argument as a hypothesis for a sweep, not as a reason to search in only one direction.
- **Grid edges limit conclusions about magnitude, not always about direction.** Six of eight selections sat on the top edge. The two-generator arm had an interior optimum on every seed, so a wider grid could only help the other arms. Lesson: check which arm is at an edge before saying whether a wider grid could flip a verdict.
- **"The decoder is static" depends on the learning rate.** Prompt-swap effects grew about sixfold between 0.001 and the selected 0.008, and further at 0.016. Lesson: tie claims about how much a model uses its conditioning to the training setting they were measured in.
- **Record transient failures even when the retry succeeds.** One checkpoint write failed (run 98). The driver kept the failure file and resumed. The resumed run matched the logged losses and gradient norms of the first attempt exactly. Lesson: keep the failure record, and verify a resumed run against the original before counting it.
- **Implement every registered rule before the first fit.** The "no development improvement" clause was coded halfway through the grid. It never triggered, but it had to be disclosed. Lesson: test every clause of the selection rule with synthetic cells before launching.

## Lessons from the grid extension (17 December 2026)

These are hand-written. The [extension review](../reviews/15-extension-review.md) has the evidence.

- **A conditional rung saves compute without adding researcher choices.** Registering "extend only if the arm selects the new rate" let the driver skip 7 of 12 second-rung runs. Every skip followed from the development scores alone.
- **Tie thresholds decide borderline cases, so register them.** The direct model moved to 0.032 on a 0.00014-nat development margin, just past the 1e-4 rule, while its test loss went the other way. Lesson: report the margin next to any selection that clears the tie rule narrowly, and do not read it as a real preference.
- **Check the publish schedule against skipped work.** A skipped run bypassed the per-rung publish, so one rung was published late. Lesson: test the driver's bookkeeping with skipped and failed cells, not only with completed ones.

## Lessons from the independent scientific audit and verification suite (17 December 2026)

These are hand-written from the [independent scientific audit](../reviews/16-independent-audit.md), backed by [`scripts/audit_rigor.py`](../../scripts/audit_rigor.py), [`scripts/verify_audit.py`](../../scripts/verify_audit.py), and [`results/audit/summary.json`](../../results/audit/summary.json).

- **Fresh held-out splits protect against post-hoc test reuse (`V3`).** Re-scoring ten registered, tuned, extended and tuned-dense contrasts on 2,048 previously unused TinyStories validation stories (196,266 target tokens; exact-hash and 5-word Jaccard screening against train, development and test) moved every point estimate by at most 0.005 nats from the same pairs on the original test. Nine kept their sign; the direct 0.032-minus-0.016 difference changed from `+0.0017` to `-0.0026` ([claims check](../../results/audit/claims_check.json)). Seven of the ten had both story and seed intervals excluding 0; the two dense contrasts and the direct 0.032-vs-0.016 contrast had seed intervals including 0. The registered static, per-token and dense contrasts at `0.001` were not re-scored. Lesson: verify exploratory test-set findings on an untouched holdout before locking final conclusions.
- **Never filter out an endpoint silently in a reporting helper (`V2`).** Filtering only `-E11.0` in `swap_by_rate()` hid dense `-E23.0` swap growth (dense two-generator, seed 0: `+0.0005` at `0.001` → `+0.0227` at `0.008` → `+0.0999` at `0.016`), sustaining the outdated claim that dense decoders were prompt-invariant. Across three seeds at `lr = 0.008`, dense one-generator swaps reached `+0.0920` to `+0.1447` nats on every seed, while dense two-generator swaps varied by seed (`+0.0227`, `+0.0010`, `+0.0980`). On seed 0, freezing the one-generator prompt raised NLL from `2.3285` to `2.3688`, 117% of its `0.0344`-nat advantage over Direct at `0.016` (`2.3628`). Lesson: pair parameter-count critiques with prompt-ablation controls at the tuned operating point.
- **Check optimization ceilings before declaring a structural failure (`V4`/`V4b`).** Staged two-level reconstruction failed the `+5%` perplexity preservation test at `lr = 0.001` (`+14.1%` to `+433.6%`), where variance-normalized MSE gave shared projections only 1.75% of the loss weight (a candidate explanation, not tested in isolation). Raising only Stage 3 to `0.016` still failed (`06` `+5.27%`, `10` `+5.34%`). Refitting Stage 2 at `0.016` from seeds not shared with the targets (10–12) and then Stage 3 (`seed = 13`) at `0.016`, with the same architecture and objective, met the rule on all three targets in one exploratory fit (`+0.96%`, `+4.42%`, `+1.35%`; upper bound for `06` `+4.56%`). That fit changed the learning rate and the Stage-2 initialization together, so it is consistent with, but does not isolate, an optimization bottleneck. Lesson: tune regression stages too before attributing reconstruction failure to architecture.
- **Test surprising baseline discrepancies across more seeds and factorial controls (`V1`/`V1b`).** Across 12 paired seeds (`0–11`), the `Direct` vs `Direct · matched` gap vanished at `lr = 0.032` (`-0.0027`, p = 0.473) while persisting on seeds `0–11` at `lr = 0.001` (12/12 seeds favored `Direct · matched`, `+0.0200`, p = 0.00045; already `10/12`, `t = +3.83` at step 200), despite blockwise orthogonal equivalence at step 0 (max FP32 error `9.1e-6`). The same 200-step check on 12 fresh seeds `100–111` at `lr = 0.001` found no gap (`-0.0016`, `t = -0.43`, `5/12`). That is evidence against a systematic generator or PRNG bug, but it leaves the gap on seeds `0–11` unexplained. Lesson: do not generalize an apparent 3-seed or small-block gap without fresh seed replications.
- **Automate regression tests for every visual and textual invariant (`V5`).** Excluding 1D RMSNorm gains from Direct weight decay changed NLL by `+0.0027` (`0.016`; story interval `[+0.0012, +0.0042]`, seed t-interval includes 0) and `+0.0009` (`0.032`), small next to the `≥ 0.08`-nat tuned contrasts, and retraining run 04 matched published NLL within `-9.6e-5`. Adding [`tests/test_rigor.py`](../../tests/test_rigor.py) locks in tie-aware Spearman correlation, non-duplicate figure filtering, sequential paper sections, and removal of stale pre-tuning caveats.

## Per-run observations

- [01 · HyperHyperLLM prompt](01/experiment.md) — Small development panel NLL from 7.420 to 3.071. Inspect held-out comparisons before interpreting this trajectory.
- [02 · Direct Transformer](02/experiment.md) — Small development panel NLL from 7.496 to 2.933. Inspect held-out comparisons before interpreting this trajectory.
- [03 · Direct · matched](03/experiment.md) — Small development panel NLL from 7.420 to 2.919. Inspect held-out comparisons before interpreting this trajectory.
- [04 · HyperLLM prompt](04/experiment.md) — Small development panel NLL from 7.420 to 3.067. Inspect held-out comparisons before interpreting this trajectory.
- [05 · HyperHyperLLM prompt](05/experiment.md) — Small development panel NLL from 7.508 to 3.018. Inspect held-out comparisons before interpreting this trajectory.
- [06 · Direct Transformer](06/experiment.md) — Small development panel NLL from 7.503 to 2.919. Inspect held-out comparisons before interpreting this trajectory.
- [07 · Direct · matched](07/experiment.md) — Small development panel NLL from 7.508 to 2.853. Inspect held-out comparisons before interpreting this trajectory.
- [08 · HyperLLM prompt](08/experiment.md) — Small development panel NLL from 7.508 to 2.956. Inspect held-out comparisons before interpreting this trajectory.
- [09 · HyperHyperLLM prompt](09/experiment.md) — Small development panel NLL from 7.403 to 3.072. Inspect held-out comparisons before interpreting this trajectory.
- [10 · Direct Transformer](10/experiment.md) — Small development panel NLL from 7.286 to 2.894. Inspect held-out comparisons before interpreting this trajectory.
- [11 · Direct · matched](11/experiment.md) — Small development panel NLL from 7.403 to 2.901. Inspect held-out comparisons before interpreting this trajectory.
- [12 · HyperLLM prompt](12/experiment.md) — Small development panel NLL from 7.403 to 3.013. Inspect held-out comparisons before interpreting this trajectory.
- [13 · HyperHyperLLM prompt LR 0.0005](13/experiment.md) — Small development panel NLL from 7.420 to 3.425. Inspect held-out comparisons before interpreting this trajectory.
- [14 · HyperHyperLLM prompt LR 0.002](14/experiment.md) — Small development panel NLL from 7.420 to 2.742. Inspect held-out comparisons before interpreting this trajectory.
- [15 · HN ← 02](15/experiment.md) — Regression objective from first logged 1.884810 to 0.000020. Weight error alone cannot establish functional preservation.
- [16 · HN ← 06](16/experiment.md) — Regression objective from first logged 1.841378 to 0.004525. Weight error alone cannot establish functional preservation.
- [17 · HN ← 10](17/experiment.md) — Regression objective from first logged 1.844569 to 0.004330. Weight error alone cannot establish functional preservation.
- [18 · HHN ← 15,16,17](18/experiment.md) — Regression objective from first logged 1.553827 to 0.002437. Weight error alone cannot establish functional preservation.
- [19 · HN ← 02 mse](19/experiment.md) — Regression objective from first logged 0.030288 to 0.000000. Weight error alone cannot establish functional preservation.
- [20 · HN ← 06 mse](20/experiment.md) — Regression objective from first logged 0.029503 to 0.000063. Weight error alone cannot establish functional preservation.
- [21 · HN ← 10 mse](21/experiment.md) — Regression objective from first logged 0.029591 to 0.000061. Weight error alone cannot establish functional preservation.
- [22 · HHN ← 19,20,21](22/experiment.md) — Regression objective from first logged 1.595475 to 0.002127. Weight error alone cannot establish functional preservation.
- [23 · HHN ← 15,16,17 mse](23/experiment.md) — Regression objective from first logged 0.044769 to 0.000071. Weight error alone cannot establish functional preservation.
- [24 · HN ← 02 cosine](24/experiment.md) — Regression objective from first logged 1.978031 to 0.000019. Weight error alone cannot establish functional preservation.
- [25 · HN ← 06 cosine](25/experiment.md) — Regression objective from first logged 1.932144 to 0.004494. Weight error alone cannot establish functional preservation.
- [26 · HN ← 10 cosine](26/experiment.md) — Regression objective from first logged 1.935547 to 0.004444. Weight error alone cannot establish functional preservation.
- [27 · HHN ← 24,25,26](27/experiment.md) — Regression objective from first logged 1.564013 to 0.002672. Weight error alone cannot establish functional preservation.
- [28 · HHN ← 15,16,17 cosine](28/experiment.md) — Regression objective from first logged 1.653985 to 0.002404. Weight error alone cannot establish functional preservation.
- [29 · HN ← 02 width 128](29/experiment.md) — Regression objective from first logged 1.752928 to 0.000006. Weight error alone cannot establish functional preservation.
- [30 · HN ← 06 width 128](30/experiment.md) — Regression objective from first logged 1.859940 to 0.001675. Weight error alone cannot establish functional preservation.
- [31 · HN ← 10 width 128](31/experiment.md) — Regression objective from first logged 1.864019 to 0.001635. Weight error alone cannot establish functional preservation.
- [32 · HHN ← 29,30,31](32/experiment.md) — Regression objective from first logged 1.500391 to 0.002719. Weight error alone cannot establish functional preservation.
- [33 · HHN ← 15,16,17 width 128](33/experiment.md) — Regression objective from first logged 1.574536 to 0.001564. Weight error alone cannot establish functional preservation.
- [34 · HN ← 02 chunk 64](34/experiment.md) — Regression objective from first logged 1.841771 to 0.245102. Weight error alone cannot establish functional preservation.
- [35 · HN ← 06 chunk 64](35/experiment.md) — Regression objective from first logged 1.849288 to 0.246261. Weight error alone cannot establish functional preservation.
- [36 · HN ← 10 chunk 64](36/experiment.md) — Regression objective from first logged 1.847138 to 0.248505. Weight error alone cannot establish functional preservation.
- [37 · HHN ← 34,35,36](37/experiment.md) — Regression objective from first logged 1.362639 to 0.003182. Weight error alone cannot establish functional preservation.
- [38 · HHN ← 15,16,17 chunk 64](38/experiment.md) — Regression objective from first logged 1.553000 to 0.254750. Weight error alone cannot establish functional preservation.
- [39 · HHN ← 15](39/experiment.md) — Regression objective from first logged 1.905148 to 0.000095. Weight error alone cannot establish functional preservation.
- [40 · HHN ← 16](40/experiment.md) — Regression objective from first logged 1.445621 to 0.001561. Weight error alone cannot establish functional preservation.
- [41 · HHN ← 17](41/experiment.md) — Regression objective from first logged 1.458903 to 0.001298. Weight error alone cannot establish functional preservation.
- [42 · HHN ← 15,16](42/experiment.md) — Regression objective from first logged 1.618855 to 0.000640. Weight error alone cannot establish functional preservation.
- [43 · HHN ← 15,17](43/experiment.md) — Regression objective from first logged 1.623591 to 0.000829. Weight error alone cannot establish functional preservation.
- [44 · HHN ← 16,17](44/experiment.md) — Regression objective from first logged 1.460661 to 0.003557. Weight error alone cannot establish functional preservation.
- [45 · HHN ← 15,16,17 early](45/experiment.md) — Regression objective from first logged 1.657142 to 0.002060. Weight error alone cannot establish functional preservation.
- [46 · HN ← 02](46/experiment.md) — Regression objective from first logged 1.830517 to 0.004038. Weight error alone cannot establish functional preservation.
- [47 · HN ← 06](47/experiment.md) — Regression objective from first logged 1.836551 to 0.004697. Weight error alone cannot establish functional preservation.
- [48 · HN ← 10](48/experiment.md) — Regression objective from first logged 1.842348 to 0.004343. Weight error alone cannot establish functional preservation.
- [49 · HHN ← 46,47,48](49/experiment.md) — Regression objective from first logged 1.454601 to 0.002416. Weight error alone cannot establish functional preservation.
- [50 · HHN ← 15,16,17](50/experiment.md) — Regression objective from first logged 1.554480 to 0.004446. Weight error alone cannot establish functional preservation.
- [51 · HHN ← 15,16,17](51/experiment.md) — Regression objective from first logged 1.552048 to 0.005075. Weight error alone cannot establish functional preservation.
- [52 · HyperHyperLLM static](52/experiment.md) — Small development panel NLL from 7.420 to 3.074. Inspect held-out comparisons before interpreting this trajectory.
- [53 · HyperLLM static](53/experiment.md) — Small development panel NLL from 7.420 to 3.041. Inspect held-out comparisons before interpreting this trajectory.
- [54 · HyperHyperLLM static](54/experiment.md) — Small development panel NLL from 7.508 to 3.019. Inspect held-out comparisons before interpreting this trajectory.
- [55 · HyperLLM static](55/experiment.md) — Small development panel NLL from 7.508 to 2.944. Inspect held-out comparisons before interpreting this trajectory.
- [56 · HyperHyperLLM static](56/experiment.md) — Small development panel NLL from 7.403 to 3.079. Inspect held-out comparisons before interpreting this trajectory.
- [57 · HyperLLM static](57/experiment.md) — Small development panel NLL from 7.403 to 2.987. Inspect held-out comparisons before interpreting this trajectory.
- [58 · HyperHyperLLM static LR 0.0005](58/experiment.md) — Small development panel NLL from 7.420 to 3.414. Inspect held-out comparisons before interpreting this trajectory.
- [59 · HyperHyperLLM static LR 0.002](59/experiment.md) — Small development panel NLL from 7.420 to 2.742. Inspect held-out comparisons before interpreting this trajectory.
- [60 · HyperHyperLLM token](60/experiment.md) — Small development panel NLL from 7.420 to 3.023. Inspect held-out comparisons before interpreting this trajectory.
- [61 · HyperLLM token](61/experiment.md) — Small development panel NLL from 7.420 to 2.953. Inspect held-out comparisons before interpreting this trajectory.
- [62 · HyperHyperLLM token](62/experiment.md) — Small development panel NLL from 7.508 to 2.941. Inspect held-out comparisons before interpreting this trajectory.
- [63 · HyperLLM token](63/experiment.md) — Small development panel NLL from 7.508 to 2.911. Inspect held-out comparisons before interpreting this trajectory.
- [64 · HyperHyperLLM token](64/experiment.md) — Small development panel NLL from 7.403 to 2.976. Inspect held-out comparisons before interpreting this trajectory.
- [65 · HyperLLM token](65/experiment.md) — Small development panel NLL from 7.403 to 2.959. Inspect held-out comparisons before interpreting this trajectory.
- [66 · HyperHyperLLM token LR 0.0005](66/experiment.md) — Small development panel NLL from 7.420 to 3.357. Inspect held-out comparisons before interpreting this trajectory.
- [67 · HyperHyperLLM token LR 0.002](67/experiment.md) — Small development panel NLL from 7.420 to 2.771. Inspect held-out comparisons before interpreting this trajectory.
- [68 · HyperHyperLLM prompt dense](68/experiment.md) — Small development panel NLL from 7.439 to 2.411. Inspect held-out comparisons before interpreting this trajectory.
- [69 · HyperLLM prompt dense](69/experiment.md) — Small development panel NLL from 7.409 to 2.406. Inspect held-out comparisons before interpreting this trajectory.
- [70 · HyperHyperLLM prompt dense](70/experiment.md) — Small development panel NLL from 7.442 to 2.443. Inspect held-out comparisons before interpreting this trajectory.
- [71 · HyperLLM prompt dense](71/experiment.md) — Small development panel NLL from 7.428 to 2.384. Inspect held-out comparisons before interpreting this trajectory.
- [72 · HyperHyperLLM prompt dense](72/experiment.md) — Small development panel NLL from 7.429 to 2.434. Inspect held-out comparisons before interpreting this trajectory.
- [73 · HyperLLM prompt dense](73/experiment.md) — Small development panel NLL from 7.391 to 2.393. Inspect held-out comparisons before interpreting this trajectory.
- [74 · HN ← 02 code seed 1](74/experiment.md) — Regression objective from first logged 1.838480 to 0.004182. Weight error alone cannot establish functional preservation.
- [75 · HN ← 06 code seed 1](75/experiment.md) — Regression objective from first logged 1.897858 to 0.000014. Weight error alone cannot establish functional preservation.
- [76 · HN ← 10 code seed 1](76/experiment.md) — Regression objective from first logged 1.845989 to 0.004726. Weight error alone cannot establish functional preservation.
- [77 · HN ← 02 code seed 2](77/experiment.md) — Regression objective from first logged 1.832005 to 0.004560. Weight error alone cannot establish functional preservation.
- [78 · HN ← 06 code seed 2](78/experiment.md) — Regression objective from first logged 1.839325 to 0.004520. Weight error alone cannot establish functional preservation.
- [79 · HN ← 10 code seed 2](79/experiment.md) — Regression objective from first logged 1.889667 to 0.000270. Weight error alone cannot establish functional preservation.
- [80 · HHN ← 15,16,17 code roll +1](80/experiment.md) — Regression objective from first logged 1.553496 to 0.004470. Weight error alone cannot establish functional preservation.
- [81 · HHN ← 15,16,17 code roll +2](81/experiment.md) — Regression objective from first logged 1.551955 to 0.004667. Weight error alone cannot establish functional preservation.
- [L01 · HyperHyperLLM prompt large](L01/experiment.md) — Small development panel NLL from 7.505 to 2.499. Inspect held-out comparisons before interpreting this trajectory.
- [82 · HyperHyperLLM prompt LR 0.002 · repeat of 14](82/experiment.md) — Small development panel NLL from 7.420 to 2.742. Inspect held-out comparisons before interpreting this trajectory.
- [83 · HyperLLM prompt LR 0.002](83/experiment.md) — Small development panel NLL from 7.420 to 2.707. Inspect held-out comparisons before interpreting this trajectory.
- [84 · Direct Transformer LR 0.002](84/experiment.md) — Small development panel NLL from 7.496 to 2.662. Inspect held-out comparisons before interpreting this trajectory.
- [85 · Direct · matched LR 0.002](85/experiment.md) — Small development panel NLL from 7.420 to 2.661. Inspect held-out comparisons before interpreting this trajectory.
- [86 · HyperHyperLLM prompt LR 0.002](86/experiment.md) — Small development panel NLL from 7.508 to 2.744. Inspect held-out comparisons before interpreting this trajectory.
- [87 · HyperLLM prompt LR 0.002](87/experiment.md) — Small development panel NLL from 7.508 to 2.663. Inspect held-out comparisons before interpreting this trajectory.
- [88 · Direct Transformer LR 0.002](88/experiment.md) — Small development panel NLL from 7.503 to 2.653. Inspect held-out comparisons before interpreting this trajectory.
- [89 · Direct · matched LR 0.002](89/experiment.md) — Small development panel NLL from 7.508 to 2.636. Inspect held-out comparisons before interpreting this trajectory.
- [90 · HyperHyperLLM prompt LR 0.002](90/experiment.md) — Small development panel NLL from 7.403 to 2.758. Inspect held-out comparisons before interpreting this trajectory.
- [91 · HyperLLM prompt LR 0.002](91/experiment.md) — Small development panel NLL from 7.403 to 2.716. Inspect held-out comparisons before interpreting this trajectory.
- [92 · Direct Transformer LR 0.002](92/experiment.md) — Small development panel NLL from 7.286 to 2.650. Inspect held-out comparisons before interpreting this trajectory.
- [93 · Direct · matched LR 0.002](93/experiment.md) — Small development panel NLL from 7.403 to 2.619. Inspect held-out comparisons before interpreting this trajectory.
- [94 · HyperHyperLLM prompt LR 0.004](94/experiment.md) — Small development panel NLL from 7.420 to 2.511. Inspect held-out comparisons before interpreting this trajectory.
- [95 · HyperLLM prompt LR 0.004](95/experiment.md) — Small development panel NLL from 7.420 to 2.441. Inspect held-out comparisons before interpreting this trajectory.
- [96 · Direct Transformer LR 0.004](96/experiment.md) — Small development panel NLL from 7.496 to 2.459. Inspect held-out comparisons before interpreting this trajectory.
- [97 · Direct · matched LR 0.004](97/experiment.md) — Small development panel NLL from 7.420 to 2.461. Inspect held-out comparisons before interpreting this trajectory.
- [98 · HyperHyperLLM prompt LR 0.004](98/experiment.md) — Small development panel NLL from 7.508 to 2.532. Inspect held-out comparisons before interpreting this trajectory.
- [99 · HyperLLM prompt LR 0.004](99/experiment.md) — Small development panel NLL from 7.508 to 2.495. Inspect held-out comparisons before interpreting this trajectory.
- [100 · Direct Transformer LR 0.004](100/experiment.md) — Small development panel NLL from 7.503 to 2.432. Inspect held-out comparisons before interpreting this trajectory.
- [101 · Direct · matched LR 0.004](101/experiment.md) — Small development panel NLL from 7.508 to 2.461. Inspect held-out comparisons before interpreting this trajectory.
- [102 · HyperHyperLLM prompt LR 0.004](102/experiment.md) — Small development panel NLL from 7.403 to 2.533. Inspect held-out comparisons before interpreting this trajectory.
- [103 · HyperLLM prompt LR 0.004](103/experiment.md) — Small development panel NLL from 7.403 to 2.475. Inspect held-out comparisons before interpreting this trajectory.
- [104 · Direct Transformer LR 0.004](104/experiment.md) — Small development panel NLL from 7.286 to 2.443. Inspect held-out comparisons before interpreting this trajectory.
- [105 · Direct · matched LR 0.004](105/experiment.md) — Small development panel NLL from 7.403 to 2.441. Inspect held-out comparisons before interpreting this trajectory.
- [106 · HyperHyperLLM prompt LR 0.008](106/experiment.md) — Small development panel NLL from 7.420 to 2.465. Inspect held-out comparisons before interpreting this trajectory.
- [107 · HyperLLM prompt LR 0.008](107/experiment.md) — Small development panel NLL from 7.420 to 2.367. Inspect held-out comparisons before interpreting this trajectory.
- [108 · Direct Transformer LR 0.008](108/experiment.md) — Small development panel NLL from 7.496 to 2.357. Inspect held-out comparisons before interpreting this trajectory.
- [109 · Direct · matched LR 0.008](109/experiment.md) — Small development panel NLL from 7.420 to 2.369. Inspect held-out comparisons before interpreting this trajectory.
- [110 · HyperHyperLLM prompt LR 0.008](110/experiment.md) — Small development panel NLL from 7.508 to 2.454. Inspect held-out comparisons before interpreting this trajectory.
- [111 · HyperLLM prompt LR 0.008](111/experiment.md) — Small development panel NLL from 7.508 to 2.387. Inspect held-out comparisons before interpreting this trajectory.
- [112 · Direct Transformer LR 0.008](112/experiment.md) — Small development panel NLL from 7.503 to 2.358. Inspect held-out comparisons before interpreting this trajectory.
- [113 · Direct · matched LR 0.008](113/experiment.md) — Small development panel NLL from 7.508 to 2.374. Inspect held-out comparisons before interpreting this trajectory.
- [114 · HyperHyperLLM prompt LR 0.008](114/experiment.md) — Small development panel NLL from 7.403 to 2.419. Inspect held-out comparisons before interpreting this trajectory.
- [115 · HyperLLM prompt LR 0.008](115/experiment.md) — Small development panel NLL from 7.403 to 2.358. Inspect held-out comparisons before interpreting this trajectory.
- [116 · Direct Transformer LR 0.008](116/experiment.md) — Small development panel NLL from 7.286 to 2.362. Inspect held-out comparisons before interpreting this trajectory.
- [117 · Direct · matched LR 0.008](117/experiment.md) — Small development panel NLL from 7.403 to 2.350. Inspect held-out comparisons before interpreting this trajectory.
- [118 · HyperHyperLLM prompt LR 0.016](118/experiment.md) — Small development panel NLL from 7.420 to 2.511. Inspect held-out comparisons before interpreting this trajectory.
- [119 · HyperLLM prompt LR 0.016](119/experiment.md) — Small development panel NLL from 7.420 to 2.360. Inspect held-out comparisons before interpreting this trajectory.
- [120 · Direct Transformer LR 0.016](120/experiment.md) — Small development panel NLL from 7.496 to 2.333. Inspect held-out comparisons before interpreting this trajectory.
- [121 · Direct · matched LR 0.016](121/experiment.md) — Small development panel NLL from 7.420 to 2.338. Inspect held-out comparisons before interpreting this trajectory.
- [122 · HyperHyperLLM prompt LR 0.016](122/experiment.md) — Small development panel NLL from 7.508 to 2.493. Inspect held-out comparisons before interpreting this trajectory.
- [123 · HyperLLM prompt LR 0.016](123/experiment.md) — Small development panel NLL from 7.508 to 2.359. Inspect held-out comparisons before interpreting this trajectory.
- [124 · Direct Transformer LR 0.016](124/experiment.md) — Small development panel NLL from 7.503 to 2.296. Inspect held-out comparisons before interpreting this trajectory.
- [125 · Direct · matched LR 0.016](125/experiment.md) — Small development panel NLL from 7.508 to 2.341. Inspect held-out comparisons before interpreting this trajectory.
- [126 · HyperHyperLLM prompt LR 0.016](126/experiment.md) — Small development panel NLL from 7.403 to 2.520. Inspect held-out comparisons before interpreting this trajectory.
- [127 · HyperLLM prompt LR 0.016](127/experiment.md) — Small development panel NLL from 7.403 to 2.355. Inspect held-out comparisons before interpreting this trajectory.
- [128 · Direct Transformer LR 0.016](128/experiment.md) — Small development panel NLL from 7.286 to 2.339. Inspect held-out comparisons before interpreting this trajectory.
- [129 · Direct · matched LR 0.016](129/experiment.md) — Small development panel NLL from 7.403 to 2.342. Inspect held-out comparisons before interpreting this trajectory.
- [130 · HyperHyperLLM static LR 0.002](130/experiment.md) — Small development panel NLL from 7.420 to 2.742. Inspect held-out comparisons before interpreting this trajectory.
- [131 · HyperLLM static LR 0.002](131/experiment.md) — Small development panel NLL from 7.420 to 2.700. Inspect held-out comparisons before interpreting this trajectory.
- [132 · HyperHyperLLM static LR 0.004](132/experiment.md) — Small development panel NLL from 7.420 to 2.507. Inspect held-out comparisons before interpreting this trajectory.
- [133 · HyperLLM static LR 0.004](133/experiment.md) — Small development panel NLL from 7.420 to 2.440. Inspect held-out comparisons before interpreting this trajectory.
- [134 · HyperHyperLLM static LR 0.008](134/experiment.md) — Small development panel NLL from 7.420 to 2.446. Inspect held-out comparisons before interpreting this trajectory.
- [135 · HyperLLM static LR 0.008](135/experiment.md) — Small development panel NLL from 7.420 to 2.359. Inspect held-out comparisons before interpreting this trajectory.
- [136 · HyperHyperLLM static LR 0.016](136/experiment.md) — Small development panel NLL from 7.420 to 2.540. Inspect held-out comparisons before interpreting this trajectory.
- [137 · HyperLLM static LR 0.016](137/experiment.md) — Small development panel NLL from 7.420 to 2.355. Inspect held-out comparisons before interpreting this trajectory.
- [138 · HyperHyperLLM prompt dense LR 0.00025](138/experiment.md) — Small development panel NLL from 7.439 to 2.884. Inspect held-out comparisons before interpreting this trajectory.
- [139 · HyperLLM prompt dense LR 0.00025](139/experiment.md) — Small development panel NLL from 7.409 to 2.851. Inspect held-out comparisons before interpreting this trajectory.
- [140 · HyperHyperLLM prompt dense LR 0.0005](140/experiment.md) — Small development panel NLL from 7.439 to 2.562. Inspect held-out comparisons before interpreting this trajectory.
- [141 · HyperLLM prompt dense LR 0.0005](141/experiment.md) — Small development panel NLL from 7.409 to 2.550. Inspect held-out comparisons before interpreting this trajectory.
- [142 · HyperHyperLLM prompt dense LR 0.002](142/experiment.md) — Small development panel NLL from 7.439 to 2.319. Inspect held-out comparisons before interpreting this trajectory.
- [143 · HyperLLM prompt dense LR 0.002](143/experiment.md) — Small development panel NLL from 7.409 to 2.365. Inspect held-out comparisons before interpreting this trajectory.
- [144 · HyperHyperLLM prompt dense LR 0.004](144/experiment.md) — Small development panel NLL from 7.439 to 2.319. Inspect held-out comparisons before interpreting this trajectory.
- [145 · HyperLLM prompt dense LR 0.004](145/experiment.md) — Small development panel NLL from 7.409 to 2.312. Inspect held-out comparisons before interpreting this trajectory.
- [146 · Direct Transformer · repeat of 02](146/experiment.md) — Small development panel NLL from 7.496 to 2.933. Inspect held-out comparisons before interpreting this trajectory.
- [147 · HyperLLM prompt LR 0.032](147/experiment.md) — Small development panel NLL from 7.420 to 2.448. Inspect held-out comparisons before interpreting this trajectory.
- [148 · Direct Transformer LR 0.032](148/experiment.md) — Small development panel NLL from 7.496 to 2.321. Inspect held-out comparisons before interpreting this trajectory.
- [149 · Direct · matched LR 0.032](149/experiment.md) — Small development panel NLL from 7.420 to 2.341. Inspect held-out comparisons before interpreting this trajectory.
- [150 · HyperLLM prompt LR 0.032](150/experiment.md) — Small development panel NLL from 7.508 to 2.460. Inspect held-out comparisons before interpreting this trajectory.
- [151 · Direct Transformer LR 0.032](151/experiment.md) — Small development panel NLL from 7.503 to 2.316. Inspect held-out comparisons before interpreting this trajectory.
- [152 · Direct · matched LR 0.032](152/experiment.md) — Small development panel NLL from 7.508 to 2.325. Inspect held-out comparisons before interpreting this trajectory.
- [153 · HyperLLM prompt LR 0.032](153/experiment.md) — Small development panel NLL from 7.403 to 2.465. Inspect held-out comparisons before interpreting this trajectory.
- [154 · Direct Transformer LR 0.032](154/experiment.md) — Small development panel NLL from 7.286 to 2.337. Inspect held-out comparisons before interpreting this trajectory.
- [155 · Direct · matched LR 0.032](155/experiment.md) — Small development panel NLL from 7.403 to 2.337. Inspect held-out comparisons before interpreting this trajectory.
- [156 · HyperLLM static LR 0.032](156/experiment.md) — Small development panel NLL from 7.420 to 2.440. Inspect held-out comparisons before interpreting this trajectory.
- [157 · HyperHyperLLM prompt dense LR 0.008](157/experiment.md) — Small development panel NLL from 7.439 to 2.324. Inspect held-out comparisons before interpreting this trajectory.
- [158 · HyperLLM prompt dense LR 0.008](158/experiment.md) — Small development panel NLL from 7.409 to 2.288. Inspect held-out comparisons before interpreting this trajectory.
- [160 · Direct Transformer LR 0.064](160/experiment.md) — Small development panel NLL from 7.496 to 2.847. Inspect held-out comparisons before interpreting this trajectory.
- [163 · Direct Transformer LR 0.064](163/experiment.md) — Small development panel NLL from 7.503 to 3.034. Inspect held-out comparisons before interpreting this trajectory.
- [166 · Direct Transformer LR 0.064](166/experiment.md) — Small development panel NLL from 7.286 to 3.009. Inspect held-out comparisons before interpreting this trajectory.
- [169 · HyperHyperLLM prompt dense LR 0.016](169/experiment.md) — Small development panel NLL from 7.439 to 2.379. Inspect held-out comparisons before interpreting this trajectory.
- [170 · HyperLLM prompt dense LR 0.016](170/experiment.md) — Small development panel NLL from 7.409 to 2.376. Inspect held-out comparisons before interpreting this trajectory.
