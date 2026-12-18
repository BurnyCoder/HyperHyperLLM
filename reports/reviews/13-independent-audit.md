# Independent audit of methods, statistics and claims

> **Erratum (18 December 2026).** Added by the [CPU-only fact-check](17-independent-fact-check.md); the review below is unchanged. The bootstrap paragraph calls the story bootstrap "the paired bootstrap of Koehn (2004)". It uses the same paired resampling of test units as [Koehn (2004, §6)](https://aclanthology.org/W04-3250/), but Koehn reports the share of resamples in which one system wins, whereas this study reports a percentile 95% interval of the paired difference (C3 in review 17).

17 December 2026 · Reviewer: Claude Code, working independently of reviews 00–12 · Audited revision [bf3c2fc](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/tree/bf3c2fc) · Recomputation: `uv run python scripts/audit_independent.py` ([script](../../scripts/audit_independent.py))

Every number below is printed by that script from archived files in [`results/`](../../results). Nothing in this review needs a GPU or a checkpoint.

## Summary of the submission

The study trains a GRU prompt encoder whose output conditions an outer generator (G). G emits every weight of an inner hypernetwork (H), and H emits all 229,696 weights of a two-layer, width-64 causal Transformer. The primary, preregistered contrast is two generators (G → H → decoder) against one generator (H → decoder) at the same decoder size, data and update budget. Two direct Transformers serve as baselines: one with a standard start, and one that starts from the generated decoder. TinyStories supplies the data, scored on positions 32–127 of 2,048 held-out validation stories. Uncertainty comes from a paired story bootstrap. The registered verdict is that one generator and both direct models beat two generators on all three seeds. Secondary arms cover static and per-token conditioning, dense one-pass generators, and a staged experiment that reconstructs known checkpoints.

## Overall assessment

The implementation is careful, and I found no bug that changes a registered number. The registered contrast is computed as specified. **The interpretation of the results, however, needs four substantive corrections (F1–F4).** The ranking holds only at one shared learning rate. The prompt-conditioned decoders barely depend on the prompt. The explanation offered for the dense models is not supported. One headline label hides a seed-level interval that includes zero. A dated [learning-rate tuning amendment](../amendment-tuning.md) was registered before any tuning run to address F1 and part of F3. Its results will be reviewed in `14-tuning-review.md`.

**Soundness: fair. Clarity: good. Reproducibility: very good.**

## Major findings

### F1. One learning rate for every arm; no per-arm tuning (major)

Every registered arm used peak learning rate 0.001. Only the two-generator prompt model was ever run at other rates (runs 13, 01 and 14, seed 0). Its test NLL fell from 3.4220 (lr 0.0005) to 3.0743 (lr 0.001) and to 2.7722 (lr 0.002). The 0.302-nat gain from doubling the rate is **6.6 times the primary effect** (+0.0455), and the loss had not yet turned upward at the largest rate tried.

Adam is invariant to diagonal rescaling of the gradient ([Kingma and Ba 2015, §2.1](https://arxiv.org/abs/1412.6980)). It is not invariant to reparameterization. The decoder weights sit behind different parameterizations in each arm, so one shared rate gives each arm a different effective step size in decoder space (see F3). Comparing architectures after unequal tuning is a well-known pitfall. [Melis, Dyer and Blunsom (2018)](https://arxiv.org/abs/1707.05589) overturned several published language-model rankings by tuning every model equally. [Dodge et al. (2019)](https://arxiv.org/abs/1909.03004) and [Lones (2021)](https://arxiv.org/abs/2108.02497) make the same point.

**Consequence.** The registered verdict is valid as stated ("at the registered learning rate"). It does not license claims about the architectures in general. **Action taken.** The [tuning amendment](../amendment-tuning.md) tunes the four primary arms over five rates on three seeds, chooses each arm's rate on development stories only, and re-tests on the test stories.

### F2. Prompt-conditioned decoders barely depend on the prompt (major)

The swap intervention E11 gives a two-generator prompt model the opening of a different story. The decoder still reads its own text. This changed loss by only **+0.0015, +0.0016 and +0.0025 nats per token** (seeds 0–2). Loss rose on just **596, 626 and 634 of 1,024** disjoint story pairs. Those counts are only modestly above the 512 (50%) expected if the swap did nothing. The effect is statistically detectable but tiny. In the dense models (E23), the swap changed loss by +0.0005, +0.0008 and +0.0002. Run 72's interval, [−0.0000, +0.0005], includes zero. The per-token swap (E18) is very different: loss rose by **+1.43 to +1.73 nats per token, on all 1,024 pairs** in every seed.

The README reported only the per-token result under "Did the generated weights use context?". That framing implied that conditioning was used in general. In fact, in the primary prompt experiment the contrast is effectively **between two differently parameterized, nearly static decoders**. This is consistent with the static-conditioning arm giving a similar depth gap (+0.0670).

**Action taken.** The README, paper abstract, website and Hugging Face card now report the prompt-swap and dense-swap ranges next to the per-token result. The text is generated from `results/analysis.json` ([`swap_range`](../../src/hyperhyperllm/reporting.py)). `analysis.json` now records, for each intervention, how many stories or pairs got worse (`raised`, `units`).

### F3. The dense models' gain was attributed to "capacity" (major)

The README stated that the [dense comparison](09-dense-and-scaling.md) "explains why capacity matters here". The dense generators train 14,739,968 and 14,741,696 parameters. That is 64 times the direct model's 229,696. Yet they emit a decoder of the same shape, and by F2 almost the same decoder for every prompt. **The function computed at test time has the direct model's capacity.** The extra parameters are a reparameterization, not extra predictive capacity.

An optimization explanation fits the evidence at least as well. In the one-generator dense model each decoder weight is θ_j = c_j + s_j·Σ_i W_ji h_i. Here h = RMSNorm(SiLU(·)) ∈ ℝ⁶⁴, so ‖h‖₁ ≤ √64·‖h‖₂ = 64, and the emission scales satisfy s_j ≤ 0.125 ([`_decoder_stats`](../../src/hyperhyperllm/model.py)). Adam bounds each coordinate's step by roughly the step size α (Kingma and Ba, §2.1). With h held fixed, one update of the output projection W can therefore move θ_j by up to 0.125·64·α = **8α**, against about α for a directly trained weight. This is only the output-projection term. The prompt encoder (embedding, GRU and condition projection) also trains, so h moves too and adds s_j·Σ_i (W_ji + ΔW_ji)·Δh_i, which this calculation does not bound. The full per-step movement of a dense decoder weight is therefore not bounded by 8α. What the argument does support is narrower: the dense parameterization gives each decoder weight more and differently scaled paths to move than a direct parameter at the same learning rate, so its effective step size differs. This is an argument, not a measurement. The amendment tests its consequence directly as H3: a tuned direct model should close at least half of the 2.917 → 2.432 gap. The [amendment](../amendment-tuning.md) uses the same fixed-h calculation to motivate its lower dense rates. That choice only widens the grid, so it does not affect the registered analysis. (Correction prompted by an automated code review of this audit.)

**Action taken.** The capacity sentence was replaced with the swap evidence, the decoder-size fact and this hypothesis, labelled as untested.

### F4. Verdict labels used story intervals only (moderate)

The registered bootstrap resamples test stories and holds the three fitted models fixed, as the preregistration says. With 196,252 scored tokens, these intervals are very narrow. They do not cover variation between training runs. I added a paired t-interval over the three per-seed differences (mean ± t₀.₉₇₅,₂·SD/√3, t₀.₉₇₅,₂ = 4.303, [NIST table](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3672.htm)):

|Comparison|Δ NLL|Story interval|Seed interval (df = 2)|
|---|---:|---|---|
|Prompt (primary)|+0.0455|[+0.0435, +0.0475]|[+0.0235, +0.0675]|
|Static|+0.0670|[+0.0650, +0.0691]|[+0.0424, +0.0916]|
|Token|+0.0405|[+0.0383, +0.0428]|[+0.0198, +0.0612]|
|**Dense**|+0.0186|[+0.0162, +0.0210]|**[−0.0205, +0.0578]**|
|Prompt vs direct|+0.1419|[+0.1392, +0.1445]|[+0.0826, +0.2011]|
|Prompt vs matched|+0.1752|[+0.1724, +0.1780]|[+0.1577, +0.1927]|
|Mean across schedules|+0.0510|[+0.0494, +0.0526]|[+0.0348, +0.0673]|

The primary conclusion survives this stricter interval. **The dense comparison does not**: its per-seed differences are +0.0051, +0.0360 and +0.0148. Three seeds give a two-degree-of-freedom interval that is wide by construction. That cuts both ways, so this result should be read as "not established across seeds" rather than as evidence of no effect.

**Action taken.** Each comparison in `analysis.json` carries `seed_interval`. The contrast tables in the README and progress report show it, and the paper's §4 states it. The verdict label now adds "seed interval includes 0" where that applies. The seed-effects figure draws both intervals. The registered decision rule is unchanged.

## Minor findings

**F5. "Partly" understated the role of shared starting values.** In the post hoc crossover, an inner generator that starts from the target's own code seed lands within **0.0003, 0.0002 and 0.0038** nats of the original target. With the other two seeds it lands **0.034–0.059** nats worse (`assignments.inner.nll_grid`). The README now says "mostly", labelled as a post hoc check.

**F6. Initialization alone produces effects as large as the primary contrast.** The two direct baselines share architecture, data order and per-tensor initial scale. They differ only in how the starting values are arranged: the matched start is the generated decoder. Yet the matched start gave lower test loss on all three seeds, by **0.0275, 0.0524 and 0.0202** nats (seed interval [−0.0086, +0.0753]). Initialization structure is therefore a plausible source of effects of the primary contrast's size (+0.0455). This is now reported in the README.

**F7. Weight decay acts on different raw parameters.** AdamW's decoupled decay ([Loshchilov and Hutter](https://arxiv.org/abs/1711.05101)) pulls the direct model's RMSNorm gains toward 0. In generator arms it pulls generated values toward the calibration center, where gains sit at 1. The rate is small (0.01 × lr per step), but the regularizer differs between arms. This is disclosed in the paper's limitations.

**F8. The test set was reused for exploratory choices.** The learning-rate sensitivity runs (13, 14) and the crossover were scored on the test stories. The README sentence saying that run 14 "beat all three baselines" compares a test-selected setting with untuned baselines. It is now labelled exploratory. The amendment selects rates on the 512 development stories only.

**F9. Endpoint routing keyed on run number (fixed).** `study.groups()` sent every run with ID ≥ 68 to the dense endpoints. New chunked runs would have received the wrong endpoints. The branch now tests `generator == "dense"`, and a test confirms runs 68–73 are unchanged ([`study.py`](../../src/hyperhyperllm/study.py), [`tests/test_tuning.py`](../../tests/test_tuning.py)).

**F10. Citations.** I checked every reference against its source. No reference was fabricated, and all 2026 arXiv identifiers resolve. These fixes were needed:

|Where|Was|Now|
|---|---|---|
|README, Irie et al.|"tested hierarchical weight updates in language modeling"|preliminary results for a hierarchical "Delta Delta Net" that performed about the same as Delta Net on WikiText-103 ([§3.1, Table 1](https://arxiv.org/abs/2106.06295))|
|README, Liao et al.|used nested generators "to build interpretable networks"|a hyperhypernetwork (App. B.2.2) generates a hypernetwork's weights while trading accuracy against complexity ([arXiv 2312.03051](https://arxiv.org/abs/2312.03051))|
|README, Eldan and Li|"to study how small language models learn to tell stories"|to test how small models can be while still writing coherent English (paper title)|
|Paper [04]|"HyperHyperNetworks"|"HyperHyperNetworks for the Design of Antenna Arrays", ICML 2021|
|Paper [07]|subtitle missing|"…: Sampling Unseen Neural Network Weights"|
|Paper §1|fast weights "inspired hierarchical updates for language models"|"led to preliminary hierarchical fast-weight language models"|
|`model.py`|UHN appendix B.6 cited for the targets|B.6 is the idea; the 1/√fan_in values are our adaptation|
|`model.py`|hypnettorch anchor `#chunked-mlp`|`#chunked-mlp-hypernetwork`|
|Literature review|Theta "§§3–4"|§§6.2–6.3|

Missing standard citations were added to the [methods review](../standardized-methods-review.md): Melis et al., Dodge et al., Lones, Adam, AdamW, SGDR, Pascanu et al. (clipping), Sennrich et al. (BPE), GPT-2 §2.3 (1/√N residual scaling), Koehn 2004 (paired bootstrap) and the NIST t-table. The paper now cites Adam, Melis et al. and Lones in its discussion.

**AI statement.** The paper attributed both the codebase and the paper to Codex alone. It now states that Codex wrote the original codebase and paper and that Claude Code performed this audit and the tuning amendment.

## What I verified and found correct

- **Calibrated initialization is exact.** The outer generator's first layer is calibrated so that SiLU(u) − SiLU(−u) = u, which holds for all u because SiLU(u) − SiLU(−u) = u·σ(u) − (−u)·σ(−u) = u(σ(u) + σ(−u)) = u. At step zero, the generated decoder therefore equals the intended draw, and the matched direct start is the same tensor.
- **Causal scoring.** Logits at positions 31–126 predict tokens 32–127. The prompt never sees a scored target. Padding is masked, and end markers count.
- **No train–test leakage found.** The development and test stories come from the TinyStories validation split. Training uses the train split only. BPE is fitted on the selected training texts only ([`data.py`](../../src/hyperhyperllm/data.py)). Near-duplicates are screened with Jaccard prefix filtering ([Xiao et al.](https://doi.org/10.1145/1367497.1367516)).
- **The bootstrap matches the preregistration**: 10,000 paired draws, PCG64 seed 20261217, percentile interval, whole stories (or disjoint swap pairs) as units, with the token-weighted ratio recomputed on every draw. This is the paired bootstrap of [Koehn (2004)](https://aclanthology.org/W04-3250/), with stories in place of sentences.
- **Parameter counts** match the code: 279,040 (two generators), 274,944 (one), 229,696 (direct), 14,739,968 and 14,741,696 (dense).
- **No selection on the test set in the registered analysis.** `_finding` and `headline` always report the designated "Prompt" contrast. Arms are not chosen by effect size. Comparisons where two generators lose are reported with the same prominence.
- **Graphs.** Bar charts start at zero, and differences are plotted around a marked zero line. Intervals are labelled with their source. The single-seed comparison chart is captioned as first-seed and descriptive.

## Reward-hacking check

I looked for signs that earlier agents optimized for passing checks rather than for correct science. I found none of these: tests that assert only on generated text, hard-coded expected numbers, silent reruns of failed seeds, deleted negative results, or changes to the registered decision rule. Score manifests are SHA-256-checked against lineage records before any comparison is computed ([`_verified`](../../src/hyperhyperllm/analysis.py)). The main risk I did find is interpretive: F2 and F3 are claims stated more strongly than the data allow. These are now corrected.

## Remaining limitations (not fixable by text)

- Three training seeds per arm and one small model size.
- Per-token arms (more than 60 minutes per fit) cannot be tuned in the available GPU time. Their conclusions stay tied to lr 0.001.
- Next-token loss does not measure story coherence. No blinded human or model-based quality evaluation was run.
- The staged experiment reconstructs known checkpoints only.

## Recommendation

Keep the registered result, worded as "at a shared learning rate of 0.001, with prompt-conditioned decoders that barely use the prompt". Do not interpret depth or dense effects causally until the tuning amendment reports. If the tuned ranking differs, report both rankings and lead with the tuned one only for the claim it supports.
