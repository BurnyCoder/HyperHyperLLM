# Review 14: equal learning-rate tuning (runs 82–146)

**Date:** 17 December 2026 · **Scope:** the [tuning amendment](../amendment-tuning.md), runs 82–146, `analysis.cells/select/tuning`, and the tuned text generated for the README, paper §4.2, model card and explorer · **Stance:** adversarial second pass, written after the grid finished. It does not rely on [review 13](13-independent-audit.md).

Every number below is printed by `uv run python scripts/tuning_review.py`, or read from [`results/analysis.json`](../../results/analysis.json) (`tuning`) and the per-run files in [`results/`](../../results/). Times are UTC.

## 1. What was run

| Family | Arms | Peak rates | Seeds | New runs |
|---|---|---|---|---|
| Primary | two generators, one generator, direct, matched direct (prompt conditioning) | 0.001 (existing runs 01–12), 0.002, 0.004, 0.008, 0.016 | 0–2 | 82–129 |
| Static (descriptive) | two, one generator | 0.001 (runs 52, 53), 0.002–0.016 | 0 | 130–137 |
| Dense (descriptive) | two, one generator | 0.00025, 0.0005, 0.001 (runs 68, 69), 0.002, 0.004 | 0 | 138–145 |
| Repeat check | direct | 0.001 | 0 | 146 (repeats 02) |

Run 82 is both the two-generator seed-0 cell at 0.002 and a repeat of run 14's configuration. All 80 grid cells finished with status `complete`. The charged time was 5,945 s of the 7,200 s cap (`logs/tuning-budget.json`). The `logs/` folder is git-ignored and stays on the training machine, so the log lines this review relies on are quoted here. No secondary run was dropped.

## 2. Did the analysis follow the registration?

| Check | Evidence | Verdict |
|---|---|---|
| Registered before any tuning result | Amendment commit `3d9392e` 16:28:03. First development scoring 16:28:44. First tuning fit (run 82) 16:31:29 (`logs/tuning-driver.log`). | Yes |
| Selection used development stories only | `select()` reads only `dev.json`. Test NLL is read only for the selected cells. | Yes |
| Would a test-set choice have differed? | The development-selected rate equals the test-best rate in **8 of 8 arms**. Development and test NLL rank the 60 primary cells with Spearman ρ = 0.998. | No leakage advantage was available |
| Tie rule (1e−4) | The closest best-vs-second gap in any arm is 0.0133 (one generator, primary). | Never triggered |
| +∞ rule | No nonfinite loss, no double crash, no cell without development improvement. | Never triggered |
| Edge rule | 6 of 8 selections sit on an edge (section 4). No runs were added, as registered. | Followed |
| Stop rule | 99.1 of 120 GPU-minutes used. | Not reached |

**Disclosed mid-run change.** The registered text counts a fit that "makes no development improvement" as +∞. The first analysis code did not implement that clause. It was added in commit `428719a` at 16:55:24, while the primary 0.004 rung was training. At that time no completed cell met the condition, and none did later. The change could therefore not alter any selection. It is still a change made while results were arriving, so it is recorded here.

**Nit.** The amendment states H3's threshold as 2.6743, the midpoint of the 4-decimal means. The code computes it from the unrounded means as 2.674243 and prints 2.6742. The tuned value (2.3637) is 0.31 below either, so the verdict does not depend on this.

## 3. Registered results

| | Registered (0.001) | Tuned |
|---|---:|---:|
| Two generators: selected rate, mean test NLL | 0.001, 3.0588 | 0.008, **2.4712** |
| One generator | 3.0133 | 0.016 (edge), **2.3860** |
| Direct | 2.9169 | 0.016 (edge), **2.3637** |
| Matched direct | 2.8836 | 0.016 (edge), **2.3691** |

| Tuned contrast | Δ NLL (two − comparator) | 95% story interval | 95% seed interval (t, df = 2) | Per seed | Registered rule |
|---|---:|---|---|---|---|
| Two vs one generator | +0.0852 | [+0.0828, +0.0876] | [+0.0687, +0.1017] | +0.0829, +0.0927, +0.0800 | favors one generator |
| Two vs direct | +0.1075 | [+0.1049, +0.1101] | [+0.0708, +0.1443] | +0.1084, +0.1219, +0.0923 | favors direct |
| Two vs matched direct | +0.1022 | [+0.0995, +0.1049] | [+0.0745, +0.1299] | +0.1150, +0.0955, +0.0960 | favors matched direct |

At the shared rate the primary contrast was +0.0455. After equal tuning it is +0.0852, and both interval types exclude zero. Tuning **widened** the gap against two generators.

- **H1 holds.** No arm selected 0.001.
- **H2 holds.** The spread fell from 0.1752 to 0.1075.
- **H3 holds.** Tuned direct reached 2.3637, below the 2.6742 threshold and below the registered dense one-generator mean of 2.4316.

The amendment registered no directional prediction for the tuned contrasts. They are reported under the original decision rule.

**Repeat checks.** Run 82 reproduced run 14's test NLL exactly (2.772197), and run 146 reproduced run 02's exactly (2.925634). On this GPU and software stack, training is bit-for-bit deterministic for a fixed configuration.

## 4. Findings

### T1. Most selections sit on the grid edge (moderate)

Direct, matched direct, one generator, static one generator and both dense arms selected the largest rate in their grids. Their tuned values are the best within the grid, not the best possible. Higher rates might widen the H2 spread or the vs-direct gaps further.

**Is the primary verdict robust to this?** Mostly. The two-generator optimum is interior. On every seed, development NLL rose from 0.008 to 0.016:

| Seed | 0.008 | 0.016 |
|---:|---:|---:|
| 0 | 2.4851 | 2.5500 |
| 1 | 2.4845 | 2.5357 |
| 2 | 2.4741 | 2.5444 |

A wider grid could lower the edge arms' selected loss, which would widen the gap in their favor. The verdict would reverse only if two generators improved again above 0.016, and nothing measured here suggests that. This is an argument from the observed curve, not a guarantee.

### T2. The dense grid's motivation was not supported (moderate)

The amendment extended the dense grid downward (0.00025, 0.0005). Its reason was a per-step bound suggesting that dense decoder weights move further per step than direct weights. [Review 13 F3](13-independent-audit.md) corrects that bound: it covers only the output projection with the hidden vector held fixed. The data contradict the expectation in either form.

| Dense arm | 0.00025 | 0.0005 | 0.001 | 0.002 | 0.004 |
|---|---:|---:|---:|---:|---:|
| Two generators, dev NLL | 2.9028 | 2.5998 | 2.4530 | 2.3916 | **2.3677** |
| One generator, dev NLL | 2.8500 | 2.5917 | 2.4529 | 2.3959 | **2.3484** |

Development loss fell monotonically with rate, and both arms chose the top of their grid. Together with H3, the evidence says every arm was under-stepped at 0.001. It does not say the dense models over-stepped. The README and paper now state the H3 result instead of the earlier "untested explanation".

### T3. Prompt use grows with the learning rate (exploratory; not registered)

The swap endpoint (E11) was scheduled for every two-generator prompt fit. The amendment made no prediction about it.

| Rate | Swap Δ NLL by seed | Pairs with higher loss |
|---:|---|---|
| 0.001 | +0.0015, +0.0016, +0.0025 | 58–62% |
| 0.008 (selected) | +0.0098, +0.0101, +0.0169 | 75–79% |
| 0.016 | +0.0564, +0.0325, +0.0589 | 83–89% |

"Prompt-conditioned decoders were nearly static" is therefore true at the registered rate only. At the selected rate, prompt use is measurable but still 85–177 times smaller than the per-token swap effect (+1.43 to +1.73). The README context paragraph and paper §4.2 now say this. The table is computed on test stories, so it is exploratory.

### T4. Static and dense versus prompt at tuned rates (descriptive, seed 0 only)

| Seed 0, selected rate | Test NLL |
|---|---:|
| Two generators: prompt 0.008 / static 0.008 / dense 0.004 | 2.4712 / 2.4772 / 2.3534 |
| One generator: prompt 0.016 / static 0.016 / dense 0.004 | 2.3883 / 2.3737 / 2.3377 |
| Direct 0.016 / matched direct 0.016 | 2.3628 / 2.3562 |

Prompt conditioning is not shown to help: static one generator scored lower than prompt one generator on this seed. The dense advantage over direct shrank from 0.49 nats at the shared rate (seed 0: 2.9256 vs 2.4395) to 0.025 (one generator) and 0.009 (two generators) on seed 0. Both dense arms and direct are at their grid edges. With one seed and no interval, none of these differences is a finding.

### T5. Transient checkpoint failure in run 98 (process; resolved)

At 16:56:02, `torch.save` failed while writing run 98's restart snapshot (`inline_container.cc:671 unexpected pos`). The driver recorded the failure in [`results/98/failure.json`](../../results/98/failure.json) and retried, resuming from the step-1536 checkpoint. The retry reproduced the first attempt's logged losses and gradient norms exactly at steps 1600 (2.64213, 1.437) and 1664 (2.61112, 1.445). The failure record is kept. `unresolved()` treats the run as recovered because its `train.json` exists. This is not a second crash, so the +∞ rule does not apply.

### T6. The test set was reused (minor; pre-existing)

Selection never touched test stories. However, the test stories were already used for the exploratory learning-rate runs 13–14 and the post hoc crossover, and now for T3. A fresh test split would be needed for a fully confirmatory tuned comparison. This is listed in [future work](../plan.md).

## 5. Reward-hacking and number-tracing checks

- **No test-based choices.** Selection reads development files only, and would not have changed under test-based selection (section 2).
- **No silent reruns.** The only retry (run 98) is on record with its failure file. The repeat checks are registered runs, not reruns.
- **Verdicts are computed, not typed.** `analysis.tuning()` compares against the registered thresholds, and the README, paper and card print those booleans.
- **Exploratory material is labelled.** The swap-by-rate table and the static and dense rows say "exploratory" or "descriptive".
- **Tuned text traced to `analysis.json`.** Checked: README tuning section, plain-English ranking paragraph, the context paragraph's swap sentence, the dense caveat, paper abstract, §4.2 and §5, and the model-card table. Each is produced from `tuning` by [`reporting.tuning_section`](../../src/hyperhyperllm/reporting.py), [`readme.plain_tuning`/`_dense_tuning`/`_swap_growth`](../../src/hyperhyperllm/readme.py) and [`paper._tuning`/`_tuned_sentence`/`_dense_sentence`](../../src/hyperhyperllm/paper.py).

## 6. Limitations that remain

- Token-conditioned arms were not tuned. Their registered conclusions stay tied to the 0.001 rate.
- Static and dense arms have one seed.
- Only the peak rate was tuned. Warm-up, weight decay, batch size and update count stay at their registered values. Different arms may prefer different values of these too ([Dodge et al. 2019](https://arxiv.org/abs/1909.03004); [Melis et al. 2018](https://arxiv.org/abs/1707.05589)).
- Six of eight selections are at an edge (T1).

## 7. Recommendation

The amendment was registered before results, run as registered, and analysed by its own rules. The selection could not have benefited from the test set. Its central result is clear: after equal learning-rate tuning, one generator and both direct models still beat two generators, by a wider margin than at the shared rate. Every interval excludes zero.

The earlier dense "capacity" story is now superseded. Most of the dense advantage was a shared-learning-rate effect (H3). Claims about prompt use must name the learning rate (T3). No further corrections are required beyond those already applied on this branch.
