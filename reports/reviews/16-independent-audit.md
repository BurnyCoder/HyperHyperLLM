# Independent Scientific Audit and Adversarial Review

> **Erratum (18 December 2026).** Added by the [CPU-only fact-check](17-independent-fact-check.md), which recomputed this review's statistics from the per-story records (213 checks, 0 discrepancies) and corrected wording that goes beyond them. The review below is unchanged; read these points with it:
> - The direct → matched map has max FP32 error 9.1e-6, not "< 9e-7", and it is a reflection (determinant −1) on seed 2, so "orthogonal transformation", not "rotation" (D1, D2).
> - `V3` re-scored ten contrasts on previously unused stories, not "every" conclusion; three have seed t-intervals including 0, the registered static, per-token and dense contrasts were not re-scored, and the direct 0.032 − 0.016 difference changed sign (+0.0017 → −0.0026) (D3, D18).
> - Tuned dense prompt dependence holds on every seed for the **one**-generator model only; dense two-generator swaps were +0.0227, +0.0010, +0.0980 by seed. Freezing the prompt removed 117% of the advantage over direct at 0.016 (D4, D5).
> - `V4b` changed the learning rate and the Stage-2 initialization together in one fit, and raising only Stage 3 to 0.016 still failed, so it is consistent with, but does not show, an optimization bottleneck. The projection loss share is 1.75%, and its causal role was not tested (D6, D10).
> - `V5a` does not rule out norm-decay bias (story interval at 0.016 [+0.0012, +0.0042]); the KV cache matches uncached decoding to 7.2e-6 in FP32, not exactly; the 200-step test on seeds 0–11 (+0.0149, 10/12) belongs next to the fresh-seed result (D7, D8, D9).
> - Test NLL was computed for every tuning cell for transparency, not "scored once" (D17).
> - Citations: the Kaggle notebook loads (HTTP 200 on GET) and its link is restored (C1); the LessWrong entry is [Nanda, *My Research Process: Key Mindsets*](https://www.lesswrong.com/posts/cbBwwm4jW6AZctymL/my-research-process-key-mindsets-truth-seeking) (C2); the practice of exempting 1-D gains and biases from weight decay is documented, for example, in [nanoGPT `configure_optimizers`](https://github.com/karpathy/nanoGPT/blob/f08abb45bd2285627d17da16daea14dda7e7253e/model.py) (C9).

**17 December 2026 · Independent NeurIPS-caliber red-team review · Prior review files `00–15` intentionally unread**

> **Independence scope.** This audit was performed from first principles directly against the source code (`src/hyperhyperllm/`), preregistration and amendment protocols, raw measurement records (`results/01–170`, `L01`), local `safetensors` checkpoints, dataset windows, rendered paper/figures/UI, and upstream academic literature. Prior review files (`reports/reviews/00–15`) and prior audit scripts were deliberately excluded so every check is genuinely independent. All offline checks are reproducible via [`scripts/audit_rigor.py`](../../scripts/audit_rigor.py) → [`results/audit/offline_audit.json`](../../results/audit/offline_audit.json), and all GPU verification experiments (`96.08` GPU-minutes total on a single local RTX 5070 Laptop GPU, zero rental cost, within the 120-minute cap) are reproducible via [`scripts/verify_audit.py`](../../scripts/verify_audit.py) → [`results/audit/summary.json`](../../results/audit/summary.json).

---

## 1. Executive Scorecard and Overall Verdict

**Overall scientific verdict: Core primary finding SOUND; two important secondary interpretations REVISED by discriminating GPU controls; reporting/visual/citation defects FIXED.**

| Audit Dimension | Status | Evidence Basis | Key Finding |
|---|---|---|---|
| **Artifact integrity & lineage** | **PASS** | SHA-256 verification (`164/164` runs, `164/164` checkpoints, `98/98` dev records) | Zero missing, corrupted, or lineage-mismatched artifacts. |
| **Preregistration chronology** | **PASS** | Git commit timestamps vs `train.json["started"]` across all 4 protocols | Zero post-hoc registration violations (`original`, `init`, `tuning`, `extension`). |
| **Gradient flow & anti-reward-hacking** | **PASS** | FP64 finite differences (`≤ 1.07e-8` rel err), causal suffix mutation (`0.00` diff), run `04` full retrain (`-9.64e-5` NLL) | True end-to-end backpropagation through both generators; zero shortcutting or future leakage. |
| **Statistical recomputation** | **PASS** | Independent from-scratch recomputation vs [`results/analysis.json`](../../results/analysis.json) | All 7 contrasts, 30 interventions, preservation ratios, crossover grids, H1–H3, P1–P3 match to `< 1e-12`. `_spearman` upgraded to exact tie-aware midranks. |
| **Data leakage & test-set reuse (`V3`)** | **PASS** | 5-word Jaccard check, 32-tok/16-tok span exclusion, fresh disjoint 2,048-story validation split (`196,266` targets) | Zero `Jaccard ≥ 0.8` pairs; overlap exclusion shifts contrasts `< 0.001` nats; every registered, tuned, extended, and dense verdict replicates cleanly on the untouched split. |
| **Primary depth verdict (2 vs 1 vs Direct)** | **CONFIRMED** | Registered `0.001`, equal dev-tuned (`0.008`/`0.016`), extended (`0.032`), and fresh split `V3` | **Systematic evidence:** Under this chunked architecture and TinyStories budget, adding a second full-weight generator increases held-out NLL relative to both one generator and direct training across all seeds (`+0.0455` at `0.001`, `+0.0852` tuned, `+0.0875` fresh split). |
| **Dense prompt dependence (`V2`)** | **REVISED** | `E23.0` rate trace + multi-seed (`0–2`) `lr=0.008` + constant-prompt causal ablation | **Causal ablation falsifies prior claim:** The published README claimed dense prompt swaps stayed `≤ +0.0008` and dense decoders were prompt-invariant. In fact `E23.0` was silently filtered out of `swap_by_rate()` and grew to `+0.0227` (`0.008`) / `+0.0999` (`0.016`) on 2-gen, and `+0.0920` to `+0.1447` on 1-gen across seeds `0–2`. Freezing the prompt on dense 1-gen erased **100%** of its gain over Direct (`2.3688` vs `2.3285`; Direct `0.016` = `2.3628`). |
| **Staged reconstruction preservation (`V4`/`V4b`)** | **REVISED** | `LR` sweep (`0.004–0.016`), tensor-balanced loss, and end-to-end unshared-seed run (`V4b`) | **Narrow optimization-dependent conclusion:** The registered `lr=0.001` preservation failure (`+14.1%` to `+433.6%`) was an under-optimization artifact compounded by 1.7% projection loss weight. Raising Stage 2 (unshared seeds `10–12`) and Stage 3 (`seed=13`) to `lr=0.016` **passes** the preregistered `+5%` preservation test on all three targets (`+0.96%`, `+4.42%`, `+1.35%`). |
| **Direct vs Direct · matched (`V1`/`V1b`)** | **RESOLVED** | Exact algebraic proof (`< 9e-7`) + `N=12` paired seeds at `0.001` and `0.032` + 200-step causal bisect on fresh seeds `100–111` | At `lr=0.032`, the apparent 3-seed/8-seed gap vanished over 12 seeds (`-0.0027`, `p = 0.473`). At `lr=0.001`, seeds `0–11` favored `Matched` on `12/12` full runs (`+0.0200`, `p = 0.00045`; already `10/12`, `+0.0149`, `t = +3.83` at step 200), **but** the exact same 200-step test on 12 fresh seeds `100–111` gave pure zero (`-0.0016`, `t = -0.43`, `5/12`), matching exact Gaussian rotational invariance (`max err < 9e-7`). |
| **Confounders & fair latency (`V5`)** | **PASS / QUANTIFIED** | `V5a` (no 1D RMSNorm decay), `V5b` (multi-draw noise), `V5c` (KV-cached latency), `V5d` (full retrain) | Direct 1D RMSNorm gain decay did not hurt Direct (`+0.0027` at `0.016`, `+0.0009` at `0.032`). Multi-draw noise matches registered single-draw estimates. Exact KV-cached latency (`7.15e-6` FP32 diff) shows `538 ms` direct vs `585 ms` prompt 2-gen vs `939 ms` uncacheable per-token. |
| **Paper, visuals, UI, Hub & citations** | **FIXED** | Full inspection of `paper.pdf`, `README.md`, `docs/*`, `release.py`, `108` external URLs | Fixed duplicate Section 4 headings, stale pre-tuning caveats on `social.png`/`poster.png`/UI/guide/Hub card, duplicate run `146` in `training.png`/`comparison.png`, missing `tuning.png` glyph legend, 6 missing upstream citations, 1 broken 404 Kaggle URL, and unexposed latency/text/ablation metrics. |

---

## 2. Protocol Chronology, Integrity, and Anti-Reward-Hacking Audit

All verification outputs in this section come directly from [`results/audit/offline_audit.json`](../../results/audit/offline_audit.json) (`scripts/audit_rigor.py`).

### 2.1 Artifact and lineage verification
- **Evaluated runs verified:** `164/164` (`0` integrity errors).
- **Local `safetensors` checkpoints verified against `train.json` SHA-256:** `164/164` (`0` mismatches).
- **Development score records (`dev.json`) verified:** `98/98` (`0` mismatches).
- **Data manifest agreement:** Local `D:\AI\hyperhyperllm\data\manifest.json` matches tracked [`results/data.json`](../../results/data.json) bit-for-bit.
- **No-development-improvement rule:** `0` runs triggered under either `train.py` (`hist[-1]["dev_loss"] >= hist[0]["dev_loss"]`) or `analysis.py` (`min(dev_curve[1:]) >= dev_curve[0]`). We note the subtle clause mismatch between `train.py:227` (final vs step 0) and `analysis.py:237` (minimum vs step 0) as minor implementation debt; it had zero effect on any run.

### 2.2 Preregistration and amendment chronology
Every protocol document was committed in git **strictly before** the earliest recorded training start timestamp of its associated runs:

| Protocol | Git Commit | Registered (UTC) | Earliest Run | Earliest Start (UTC) | Violations |
|---|---|---|---|---|---|
| Original preregistration | `d5271c3` | `2026-12-17T01:09:21Z` | `01` | `2026-12-17T01:29:50Z` | `0` |
| Initialization amendment | `7114276` | `2026-12-17T01:57:52Z` | `74` | `2026-12-17T01:59:30Z` | `0` |
| Learning-rate tuning amendment | `3d9392e` | `2026-12-17T16:28:03Z` | `82` | `2026-12-17T16:31:29Z` | `0` |
| Upward grid extension | `61fedc8` | `2026-12-17T19:00:04Z` | `147` | `2026-12-17T19:02:28Z` | `0` |

### 2.3 Anti-reward-hacking and implementation correctness
- **Complete weight generation verified:** In `Chain` (`levels=2`), only `root` (and `embed`/`gru`/`condition` for conditional modes) exist in `named_parameters()`. Both `θ₂` and `θ₃` are materialized freshly on every forward pass and bound to meta-device `_Inner` and `_Decoder` templates via `torch.func.functional_call(..., strict=True)` (`src/hyperhyperllm/model.py:240-254`). No hidden base weights, adapters, or detached copies exist.
- **Exact FP64 finite-difference gradient check:** Directional derivatives along random unit vectors in FP64 matched PyTorch autograd across **every single parameter tensor** of both 2-stage chunked and 2-stage dense chains:
  - Chunked 2-stage (`9/9` tensors): max relative error `1.07e-8` (`gru.weight_hh_l0`; all `root.*` tensors `≤ 8.60e-10`).
  - Dense 2-stage (`7/7` tensors): max relative error `6.68e-10` (`gru.bias_hh_l0`).
- **Causal non-leakage under suffix mutation:** Replacing continuation tokens `32..127` with different tokens produced `0.00` maximum absolute logit difference at prefix position `31` (prompt mode) and across all earlier prefix positions (token mode).
- **Standalone staged restoration:** `networks.materialize()` (`src/hyperhyperllm/networks.py:50-59`) reconstructs a Stage 3 decoder purely from the frozen HHN weights via a meta/shell `template()`, loading zero original LM or HN weights.
- **End-to-end training reproducibility (`V5d`):** Retraining registered run `04` (1-generator prompt, seed 0, `lr=0.001`) from scratch on the RTX 5070 reproduced published test NLL `3.037124` as `3.037027` (**Δ = `-9.64e-5` nats**, within expected non-deterministic BF16/SDPA GPU noise; max parameter absolute diff `0.0347`).

---

## 3. Mathematical and Field-Standards Verification

Every mathematical component in [`src/hyperhyperllm/model.py`](../../src/hyperhyperllm/model.py), [`train.py`](../../src/hyperhyperllm/train.py), [`evaluate.py`](../../src/hyperhyperllm/evaluate.py), and [`analysis.py`](../../src/hyperhyperllm/analysis.py) was verified line by line against primary upstream definitions:

1. **Decoder architecture:** Standard pre-RMSNorm causal Transformer with untied input/output embeddings (`1024 × 64`), 4-head rotary position embeddings (`base = 10000`, adjacent-pair rotation matching [Su et al. 2021](https://arxiv.org/abs/2104.09864)), RMSNorm (`eps = 1e-5`, [Zhang & Sennrich 2019](https://arxiv.org/abs/1910.07467)), GELU FFN (`width 256`, [Hendrycks & Gimpel 2016](https://arxiv.org/abs/1606.08415)), and residual output scaling by `1 / sqrt(2 * num_blocks)`. **Verified sound.**
2. **Paired-orthogonal SiLU calibration:** Using the exact identity $\mathrm{SiLU}(u) - \mathrm{SiLU}(-u) = u\sigma(u) + u\sigma(-u) = u$, stacking `first = [Q; -Q]` and `second = [R, -R]` with orthogonal `Q, R ∈ O(32)` maps `Z` to `Z @ Q^T @ R^T` exactly at initialization while letting both halves diverge smoothly during optimization. **Verified mathematically exact to `< 9e-7` in FP32.**
3. **Variance-normalized MSE (`normalized_mse`) & Stage 3 projection imbalance:** `model.py:133-150` adapts layer-wise variance normalization from [Schürholt et al. (2022, Eq. 2)](https://arxiv.org/pdf/2209.14733), pooling population variance across targets per tensor (`correction=0`) and averaging across **all scalars**. At Stage 3 (`HHN → HN`), `codes` contains `229,696` scalars (`98.25%`) while `first` (`2,048`) and `second` (`2,048`) contain only `1.75%` combined, even though `first` and `second` multiply all `7,178` chunks during decoding. In [`results/audit/offline_audit.json`](../../results/audit/offline_audit.json), this creates `15.3×–52.7×` normalized MSE amplification from HN weight space to decoder weight space at `lr=0.001` (e.g., run `18` target B: HN NMSE `0.00340` → decoder NMSE `0.12624`, `37.1×`; run `40`: `0.00156` → `0.08225`, `52.7×`).
4. **Weight decay on Direct 1D RMSNorm gains:** Applying flat `AdamW(weight_decay=0.01)` ([Loshchilov & Hutter 2019](https://arxiv.org/abs/1711.05101)) to the flat `Direct.direct` vector decays its five 1D RMSNorm gain vectors (unlike standard Transformer practice where 1D gains are exempt from decay). Across runs `120`/`148`, Direct RMSNorm gain means shrank from `1.000` at step 0 to `0.595` (`lr=0.016`) and `0.471` (`lr=0.032`, min `0.101`). Causal test **`V5a`** below directly tests whether this hurt Direct.
5. **Spearman rank correlation (`analysis.py:286`):** The original `argsort(argsort(v))` implementation lacked average-rank tie handling. Although the 60 primary tuning cells had `0` ties (exact match `ρ = 0.998222`), we upgraded `_spearman` to exact midrank correlation matching `scipy.stats.spearmanr` and locked it with a regression test in [`tests/test_rigor.py`](../../tests/test_rigor.py).

---

## 4. Data Leakage, Contamination, and Fresh Holdout Verification (`V3`)

### 4.1 Offline leakage & outlier sensitivity
From [`results/audit/offline_audit.json`](../../results/audit/offline_audit.json):
- **Train–test & dev–test near-duplicate check:** `0` pairs with 5-word Jaccard `≥ 0.8` across decoded windows or full stories (`data.py` screening verified exact).
- **Sub-window phrase overlap (inherent to synthetic TinyStories):** `79/2,048` test stories shared an exact 32-token opening prefix with at least one training story (typical TinyStories formulaic starts like *"Once upon a time, there was a little girl named..."*), and `313/2,048` contained an exact 16-token continuation span present in train (`365/2,048` union). Excluding **all 365** overlap stories (`1,683` strictly clean stories) changed every contrast by **`< 0.001` nats**:
  - Registered Prompt (2 vs 1): `+0.04551` → `+0.04455` (`clean`), `+0.04993` (`overlap-only`).
  - Tuned Prompt (`0.008` vs `0.016`): `+0.08521` → `+0.08428` (`clean`).
  - Extended Prompt vs Direct (`0.032`): `+0.10581` → `+0.10501` (`clean`).
- **Outlier & bootstrap stability:** Trimming the top 1% most extreme paired story differences shifted every registered contrast by `< 0.002` nats (`+0.04551` → `+0.04404`). Running a 20,000-draw bootstrap with an independent RNG seed matched published 95% bounds to `±0.0001`.

### 4.2 `V3`: Fresh, uncontaminated 2,048-story validation split
Because the original 2,048-story test set was scored repeatedly across exploratory sweeps (e.g., run `14`) and amendments, `V3` constructed a **brand-new 2,048-story test split** (`196,266` valid continuation targets; manifest SHA-256 `16e826ea...`, [`results/audit/v3_fresh_test.json`](../../results/audit/v3_fresh_test.json)) drawn from unused rows of the pinned TinyStories validation Parquet shard (`21,990` rows, excluding all `2,560` existing dev/test stories and enforcing exact SHA-256 + 5-word Jaccard `< 0.8` disjointness against train, dev, and original test). All frozen checkpoints were scored once:

| Comparison | Original Test Δ [95% story CI] | Fresh Split `V3` Δ [95% story CI] | `V3` Seed t-CI (df=2) | `V3` Seed p | Replicates? |
|---|---:|---:|---|---:|---|
| Registered Prompt (`2 vs 1`, `0.001`) | `+0.04551` `[+0.04350, +0.04753]` | **`+0.04484`** `[+0.04262, +0.04702]` | `[+0.0225, +0.0671]` | `0.0131` | **Yes** |
| Registered Prompt vs Direct (`0.001`) | `+0.14186` `[+0.13925, +0.14452]` | **`+0.14065`** `[+0.13800, +0.14332]` | `[+0.0767, +0.2046]` | `0.0110` | **Yes** |
| Registered Prompt vs Matched (`0.001`) | `+0.17521` `[+0.17245, +0.17796]` | **`+0.17310`** `[+0.17033, +0.17578]` | `[+0.1505, +0.1957]` | `0.0009` | **Yes** |
| Tuned Prompt (`0.008 vs 0.016`) | `+0.08521` `[+0.08280, +0.08761]` | **`+0.08753`** `[+0.08511, +0.09000]` | `[+0.0650, +0.1100]` | `0.0036` | **Yes** |
| Tuned Prompt vs Direct (`0.016`) | `+0.10754` `[+0.10490, +0.11014]` | **`+0.10808`** `[+0.10546, +0.11074]` | `[+0.0672, +0.1490]` | `0.0076` | **Yes** |
| Tuned Prompt vs Matched (`0.016`) | `+0.10219` `[+0.09945, +0.10493]` | **`+0.10279`** `[+0.10003, +0.10559]` | `[+0.0763, +0.1293]` | `0.0036` | **Yes** |
| Extended Prompt vs Direct (`0.032`) | `+0.10581` `[+0.10318, +0.10835]` | **`+0.11069`** `[+0.10799, +0.11342]` | `[+0.0871, +0.1342]` | `0.0024` | **Yes** |
| Direct `0.032` minus Direct `0.016` | `+0.00173` (seed tie on dev `0.00014`) | **`-0.00261`** `[-0.00471, -0.00049]` | `[-0.0201, +0.0148]` | `0.5864` | **Tied** |
| Dense 1-gen (`0.008`) minus Direct (`0.016`) | `-0.02842` `[-0.03127, -0.02560]` | **`-0.02823`** `[-0.03107, -0.02544]` | `[-0.0594, +0.0029]` | `0.0599` | **Yes (3/3 seeds)** |
| Dense 2-gen minus Dense 1-gen (`0.008`) | `+0.00832` `[+0.00567, +0.01088]` | **`+0.00840`** `[+0.00587, +0.01096]` | `[-0.0326, +0.0494]` | `0.4707` | **Inconclusive across seeds** |

**Conclusion (`V3`):** Zero evidence of test-set reuse bias. Every directional headline, tuned contrast, and dense comparison replicates cleanly on untouched data. Direct `0.016` and Direct `0.032` are empirically indistinguishable (`p = 0.59` across seeds).

---

## 5. Discriminating GPU Verification Experiments (`V1`, `V1b`, `V2`, `V4`, `V4b`, `V5`)

### 5.1 `V2`: Tuned dense generators ARE strongly prompt-dependent — falsifying the published "prompt-invariant dense" caveat

Published `README.md` (`readme.py:_dense_caveat`) stated that swapping dense prompts changed loss by at most `+0.0008` nats and concluded *"so the extra parameters did not produce a prompt-dependent decoder."* Our audit discovered that `reporting.py:swap_by_rate()` filtered only `-E11.0`, **silently dropping `-E23.0`** from the tuning swap table. Tracing `-E23.0` on already-archived checkpoints showed dense 2-gen prompt swaps rose monotonically with learning rate (`0.00025`: `+0.0002`, `0.001`: `+0.0005`, `0.002`: `+0.0016`, `0.004`: `+0.0173`, `0.008` run `157`: `+0.0227`, `0.016` run `169`: **`+0.0999`**, `936/1024` pairs worse).

To test this causally across multiple seeds, **`V2`** ([`results/audit/v2_dense_multiseed.json`](../../results/audit/v2_dense_multiseed.json)):
1. Evaluated `E23` prompt swaps on tuned dense 1-gen (`158`, `lr=0.008`, seed 0), which had no registered swap endpoint.
2. Trained tuned dense 2-gen and dense 1-gen on seeds `1` and `2` at `lr=0.008` (creating full 3-seed panels) with `E23` swaps.
3. Trained a **constant-prompt causal ablation** (`dense_L1_s0_constprompt`): identical `14.74M`-parameter dense 1-gen architecture, seed `0`, and `lr=0.008`, except the GRU receives a fixed dummy prompt (`torch.ones`) while the decoder sees the real text.

| Model (`lr = 0.008` unless noted) | Seed 0 NLL | Seed 1 NLL | Seed 2 NLL | 3-Seed Mean | `E23` Prompt Swap Δ NLL (Pairs Worse / 1024) |
|---|---:|---:|---:|---:|---|
| Dense 1-gen (`158` + `V2`) | `2.32846` | `2.34197` | `2.33543` | **`2.33529`** | `+0.09201` (`777`), `+0.12201` (`889`), `+0.14471` (`897`) |
| Dense 2-gen (`157` + `V2`) | `2.34462` | `2.35975` | `2.32644` | `2.34360` | `+0.02269` (`805`), `+0.00103` (`596`), `+0.09798` (`864`) |
| **Constant-prompt Dense 1-gen control (`V2`)** | **`2.36875`** | — | — | — | `0.00000` (by construction) |
| Direct Transformer (`lr = 0.016`) | `2.36282` | `2.35139` | `2.37692` | `2.36371` | `0.00000` (static) |
| Direct Transformer (`lr = 0.032`) | `2.36644` | `2.35924` | `2.37064` | `2.36544` | `0.00000` (static) |

**Key causal findings (`V2`):**
- **Prompt conditioning drives 100% of tuned dense 1-gen's gain over Direct:** Freezing the prompt on seed 0 worsened NLL by **`+0.04029` nats** (`[+0.03622, +0.04437]`), from `2.32846` to `2.36875` — **`+0.00593` worse than Direct `0.016`** (`2.36282`, `[+0.00188, +0.00995]`). Thus the tuned dense advantage is **not** a static overparameterization/optimization artifact; it is genuine prompt-conditioned weight adaptation.
- **Tuned dense 1-gen beats Direct across seeds:** Across seeds `0–2`, dense 1-gen (`0.008`) beat Direct `0.032` by **`-0.03015`** (3/3 seeds; seed t-CI `[-0.0581, -0.0022]`, `p = 0.043`) and Direct `0.016` by **`-0.02842`** (3/3 seeds; seed t-CI `[-0.0703, +0.0134]`, `p = 0.100`).
- **Dense depth (2-gen vs 1-gen) at `0.008` is inconclusive across seeds:** Mean `+0.00832` (`seed 0: +0.0162`, `seed 1: +0.0178`, `seed 2: -0.0090`; seed t-CI `[-0.0290, +0.0456]`, `p = 0.439`). Notably, seed 2 of dense 2-gen (`2.32644`) developed strong prompt dependence (`E23 = +0.0980`) and outperformed dense 1-gen (`2.33543`), whereas seed 1 (`2.35975`) stayed nearly static (`E23 = +0.0010`).

### 5.2 `V4` & `V4b`: Staged two-level reconstruction PASSES the +5% preservation test once learning rate is tuned (with strictly unshared seeds)

In registered run `18` (`lr = 0.001`), Stage 3 (`HHN ← 15, 16, 17`) failed the `+5%` perplexity preservation test on all three targets (`+14.08%`, `+433.59%`, `+168.52%`), and target A (`02`) was confounded by sharing step-0 random draws with the generators.

**`V4` diagnostic ([`results/audit/v4_staged_lr.json`](../../results/audit/v4_staged_lr.json)):**
- Raising unshared Stage 2 (`HN ← 06`) from `lr = 0.001` (`+5.24%` PPL) to `0.004` / `0.008` / `0.016` dropped perplexity degradation monotonically to `+0.61%` / `+0.25%` / **`+0.014%`** (`KL = 0.00028`, `NMSE = 9.4e-6`).
- Rebalancing Stage 3's loss (`1/3` weight each on `codes`, `first`, `second`) at `lr = 0.001` slashed HN→decoder error amplification from `37.1×` to `5.7×` and cut target B's PPL degradation from `+433.6%` to `+125.1%`, confirming the projection-weighting mechanism.
- Raising Stage 3 (`HHN ← 15, 16, 17`) to `lr = 0.016` cut training loss `2,400×` (`0.00244 → 1.04e-6`) and dropped final PPL changes to `+0.04% / +5.27% / +5.34%`, matching the frozen `lr = 0.001` Stage 2 parents (`+0.03% / +5.24% / +5.35%`) with `~0.0%` incremental Stage 3 degradation.

**`V4b` end-to-end verification ([`results/audit/v4b_staged_e2e.json`](../../results/audit/v4b_staged_e2e.json)):**
To test whether the full two-stage pipeline passes preservation **without any shared initialization draws**, we trained three Stage 2 HNs (`02, 06, 10`) at `lr = 0.016` with independent seeds `10, 11, 12`, froze them, and trained one 3-target Stage 3 HHN (`seed = 13`, `lr = 0.016`, identical architecture, `4,096` updates, standard `normalized_mse`):

| Target | Original PPL | Stage 2 (`lr=0.016`, unshared) PPL Δ [KL] | Stage 3 E2E (`lr=0.016`, `seed=13`) PPL Δ [95% CI] | Intended KL vs Wrong-ID KL | Intended Agreement | Passes `≤ +5%`? |
|---|---:|---:|---:|---:|---:|---|
| **A (`02`)** | `18.646` | `+0.010%` [`0.00018`] | **`+0.959%`** `[+0.893%, +1.025%]` | **`0.00896`** vs `0.4226 / 0.4221` | `92.18%` | **PASS** |
| **B (`06`)** | `18.497` | `+0.041%` [`0.00057`] | **`+4.416%`** `[+4.271%, +4.560%]` | **`0.04237`** vs `0.4514 / 0.4467` | `84.26%` | **PASS** |
| **C (`10`)** | `18.311` | `+0.030%` [`0.00042`] | **`+1.349%`** `[+1.268%, +1.430%]` | **`0.01320`** vs `0.4299 / 0.4258` | `90.56%` | **PASS** |
| **Joint verdict** | — | All 3 pass (`< 0.05%`) | **PRESERVED (3/3 upper bounds ≤ 5%)** | `10×–47×` lower KL on intended ID | `84.3%–92.2%` | **PASS** |

**Conclusion (`V4`/`V4b`):** The registered `lr = 0.001` preservation contradiction reflects insufficient optimization step size for weight regression, not an architectural impossibility for two-stage memorization of 3 known decoders. As in the preregistration, this tests known-checkpoint memorization (`705,472` HHN scalars for `689,088` total decoder weights) and makes no claim about unseen target generalization.

### 5.3 `V1` & `V1b`: Resolving the `Direct` vs `Direct · matched` initialization paradox (`N = 12` seeds)

Algebraically, we proved that `Chain(levels=0, matched=True)` (`w_m`) and `Chain(levels=0, matched=False)` (`w_d`) satisfy `w_m = center + scale * (Z @ M)` to `max abs err < 9e-7` where `M = Q^T R^T ∈ O(32)` (`||M^T M - I||_max < 9e-6`) and `Z = (w_d - center) / scale` is the exact same `torch.randn(229696)` tensor. Over `500` seeds, step-0 loss of `Direct` vs `Direct · matched` differs by `+0.000042` (`t = +0.01`), and `10M`-element checks of `torch.randn` show kurtosis `3.0006` and lag `1–16` autocorrelations `< 6e-4`.

Yet in the registered 3-seed panel (`0–2`), `Direct · matched` beat `Direct` on 3/3 seeds at `lr = 0.001` (`+0.03335`) and lost on 3/3 seeds at `lr = 0.032` (`-0.01239`). We expanded this to **`N = 12` paired seeds (`0..11`)** at both learning rates plus two factorial controls on seeds `0..3` (`direct_indep` initialized from independent PyTorch seed `s + 1000` on data order `s`; `direct_numpy_ortho` applying a fresh Mezzadri Haar-uniform NumPy QR orthogonal rotation to `Z_d`) ([`results/audit/v1_direct_matched.json`](../../results/audit/v1_direct_matched.json), [`results/audit/v1b_paradox_resolution.json`](../../results/audit/v1b_paradox_resolution.json)):

| Learning Rate | Subset / Control | `Direct` Mean | `Comparator` Mean | Mean `Direct − Comp` | Paired `t` | Two-Sided `p` | `Direct > Comp` Count |
|---|---|---:|---:|---:|---:|---:|---:|
| `0.001` | Registered seeds `0–2` (`Direct` vs `Matched`) | `2.91692` | `2.88357` | `+0.03335` | `+3.42` | `0.0759` | `3 / 3` |
| `0.001` | Fresh seeds `3–7` (`V1`) | `2.91071` | `2.89660` | `+0.01412` | `+3.08` | `0.0369` | `5 / 5` |
| `0.001` | Fresh seeds `8–11` (`V1b`) | `2.90781` | `2.89059` | `+0.01722` | `+2.85` | `0.0653` | `4 / 4` |
| **`0.001`** | **All 12 seeds `0–11` (`Direct` vs `Matched`)** | **`2.91130`** | **`2.89134`** | **`+0.01996`** | **`+4.92`** | **`0.00045`** | **`12 / 12`** |
| `0.001` | Seeds `0–3`: `Direct` vs `Direct_indep (s+1000)` | `2.91544` | `2.90139` | `+0.01405` | `+2.12` | `0.1242` | `4 / 4` |
| `0.001` | Seeds `0–3`: `Direct` vs `Direct_numpy_ortho` | `2.91544` | `2.90785` | `+0.00759` | `+2.81` | `0.0673` | `3 / 4` |
| `0.032` | Registered seeds `0–2` (`Direct` vs `Matched`) | `2.36544` | `2.37783` | `-0.01239` | `-10.98` | `0.0082` | `0 / 3` |
| `0.032` | Fresh seeds `3–7` (`V1`) | `2.36566` | `2.37148` | `-0.00583` | `-1.19` | `0.3009` | `1 / 5` |
| `0.032` | Fresh seeds `8–11` (`V1b`) | `2.37854` | `2.36996` | `+0.00858` | `+1.56` | `0.2171` | `3 / 4` |
| **`0.032`** | **All 12 seeds `0–11` (`Direct` vs `Matched`)** | **`2.36990`** | **`2.37256`** | **`-0.00266`** | **`-0.74`** | **`0.4728`** | **`4 / 12`** |
| `0.001` (step 200) | Early bisect seeds `0–11` (`Direct` vs `Matched`) | — | — | `+0.01492` | `+3.83` | `0.0028` | `10 / 12` |
| `0.001` (step 200) | Fresh bisect seeds `100–111` (`Direct` vs `Matched`) | — | — | `-0.00163` | `-0.43` | `0.675` | `5 / 12` |
| `0.001` (step 200) | Fresh bisect seeds `100–111` (`Direct` vs exact `Z@Q^T@R^T`) | — | — | `-0.00157` | `-0.42` | `0.683` | `5 / 12` |
| `0.001` (step 200) | Fresh bisect seeds `100–111` (NumPy `Z` vs `Z@O_haar`) | — | — | `-0.00944` | `-1.93` | `0.080` | `4 / 12` |

**Interpretation (`V1`/`V1b`):**
1. At the **tuned/extended optimum (`lr = 0.032`)**, the apparent 3-seed discrepancy (`p = 0.008`) was a **small-sample fluke** that vanished completely over 12 seeds (`-0.00266`, `p = 0.473`, 3/4 new seeds `8–11` flipped sign).
2. At **`lr = 0.001`**, seeds `0–11` showed a striking streak (`12/12` full runs `+0.01996`, `p = 0.00045`; already `10/12`, `+0.01492`, `t = +3.83` by step 200). To test whether this reflected any systematic PyTorch/MT19937 or generator artifact rather than a seed-block fluctuation, we ran a 200-step causal bisect on **12 completely fresh seeds `100–111`** comparing `PyTorch Direct vs Matched`, `PyTorch Direct vs exact Z @ Q^T @ R^T`, and `NumPy PCG64 Z vs Z @ O_haar`. The effect disappeared completely (`-0.00163`, `t = -0.43`, `5/12` positive; exact rotation `-0.00157`, `5/12`; NumPy `-0.00944`, `4/12`), and per-tensor/early-draw CPU diagnostics confirmed zero PRNG correlation or scale drift between `s = 0..11` and `s = 100..111`. This confirms that there is **no code bug or systematic bias in `Direct · matched`** and matches exact Gaussian rotational invariance (caveat: the fresh-seed bisect ran 200 steps rather than 2,048 steps, though the `0–11` effect was already strongly present at step 200).

### 5.4 `V5`: Confounder Controls, Multi-Draw Noise, and Exact KV-Cached Latency

From [`results/audit/v5_confounders.json`](../../results/audit/v5_confounders.json):

- **`V5a` — Direct 1D RMSNorm weight-decay control:** Excluding the 5 RMSNorm 1D gain vectors inside `Direct.direct` from decoupled AdamW weight decay (`0.01`) produced negligible change on 3 seeds:
  - `lr = 0.016`: `no_norm_wd − orig = +0.00268` (seed t-CI `[-0.0034, +0.0088]`, `p = 0.201`).
  - `lr = 0.032`: `no_norm_wd − orig = +0.00094` (seed t-CI `[-0.0155, +0.0174]`, `p = 0.829`).
  - **Verdict:** Decaying 1D gains did **not** handicap the Direct baseline (and in fact nudged `0.016` slightly lower).
- **`V5b` — Multi-draw Gaussian weight noise stability:** Registered noise controls (`E13`, `E19`) used one fixed random direction per level. Across 10 independent noise draws on run `01` (prompt) and 3 draws on run `60` (per-token):
  - Run `01` `θ₂` (HN): mean `+0.00404 ± 0.00027` (`min +0.00358`, `max +0.00443`; registered draw 0 was `+0.00401`).
  - Run `01` `θ₃` (decoder): mean `+0.00229 ± 0.00018` (`min +0.00202`, `max +0.00250`; registered draw 0 was `+0.00240`).
  - Run `60` `θ₂` (HN): mean `+0.00357 ± 0.00023` (`registered +0.00362`); `θ₃` (decoder): mean `+0.00189 ± 0.00031` (`registered +0.00210`).
  - **Verdict:** Single-draw estimates are representative (`CV < 17%`), and `θ₂` sensitivity consistently exceeds `θ₃` sensitivity by `~1.8×`.
- **`V5c` — Fair KV-cached vs uncached batch-1 inference latency:** Registered `E20`/`E24` omits KV caching even for static/direct models. Implementing an exact KV-cached decoder verified against `model.decode()` (`max FP32 CPU logit diff = 7.15e-6`, `BF16 GPU diff = 2.44e-4`) yields (median over 32 timed 96-token forced generations after 3 warm-ups):
  - Direct (`02`) **with KV cache**: **`538.2 ms`** total (`0.04 ms` mat + `538.1 ms` decode; `178.4 tok/s`, Python eager launch-bound at `d=64`, `L=2`).
  - Prompt 2-gen (`01`) **with KV cache**: **`584.7 ms`** total (`2.51 ms` mat + `581.8 ms` decode; `164.2 tok/s`).
  - Direct (`02`) **uncached**: `683.5 ms` (`140.5 tok/s`).
  - Per-token 2-gen (`60`, **cannot KV-cache**): **`939.5 ms`** (`102.2 tok/s`, `1.75×` slower than KV-cached Direct at `context=128`, scaling quadratically with length).
- **`V5d` — End-to-end training reproduction:** Retraining run `04` matched published test NLL `3.03712` within `-9.64e-5` (`3.03703`) in `62.5 s`.

---

## 6. Paper, Visuals, UI, Documentation, and Hugging Face Card Audit

Every defect below was identified independently and fixed directly in code/templates (preserving all existing information and visualizations):

1. **Duplicate/broken section numbering in `paper.pdf` (`paper.py`):** Section 4 previously jumped `4 → 4.2 → 4.3 → 4.1 → 4.2 → 4.3`. Fixed to sequential `4 → 4.1 → 4.2 → 4.3 → 4.4 → 4.5` with all internal cross-references updated and locked by `tests/test_rigor.py`.
2. **Stale pre-tuning caveats in publicity graphics, UI, guide, and Hugging Face card:** `docs/social.png`, `docs/poster.png`, `docs/guide.md`, `reporting.py:baseline_summary()`, and the live Hugging Face model card still printed `"Baselines had no rate sweep"` / `"The baselines did not receive the same sweep"` even after equal tuning and extension completed. Updated everywhere via `reporting.py`, `paper.py`, `release.py`, `docs/guide.md`, and `docs/index.html`, and refreshed `docs/overview.png`.
3. **Silent omission of dense swaps (`E23.0`) and outdated dense caveat:** Fixed `reporting.py:swap_by_rate()` to display both `-E11.0` and `-E23.0` tables, and updated `readme.py:_dense_caveat()` and `release.py:_context()` to distinguish `lr = 0.001` from tuned dense prompt dependence (`V2`).
4. **Duplicate repeat-check run `146` leaking into figures (`report.py`):** Lines `122` and `138` lacked `registered(r)`, causing run `146` (repeat of `02`) to appear in `docs/training.png` and `docs/comparison.png` and wrap matplotlib's 10-color cycle (`01`/`L01` shared blue). Added `registered(r)` filter and explicit 12-color palette.
5. **Missing inline glyph legend in `docs/tuning.png` (`report.py`):** Circles (registered selection), squares (extended selection), upward triangles (y-clipped means), and shaded regions (extension rates) had no in-figure legend. Added explicit legend entries.
6. **Preregistered metrics omitted from `paper.pdf` and `README.md`:** Latency (`E20`/`E24` + KV cache), generation diagnostics (`eos_rate = 0.0%` across all models, repeated 3-gram fraction `13.8%–56.3%`, train 8-gram overlap `6.4%–46.8%`), and staged ablations (`19–45`, notably `chunk=64` 2:1 collapse in runs `34–38` to NLL `5.15–8.53`, Stage 3 plain MSE run `23` at `3.615`, and width=128 run `33` at `3.509` outperforming variance-normalized MSE run `18` at `3.848`) are now surfaced programmatically in `README.md` and `paper.pdf` Appendix F.
7. **Missing upstream citations in `paper.pdf`:** Added Su et al. (2021, RoPE), Zhang & Sennrich (2019, RMSNorm), Hendrycks & Gimpel (2016, GELU), Cho et al. (2014, GRU), Elfwing et al. (2018, SiLU), and Loshchilov & Hutter (2019, AdamW) on a dedicated final References + AI statement page.
8. **Future work sync & broken URL:** Synced `templates/README.md.in` and `docs/index.html` with `reports/plan.md` (marking grid extension and fresh-split verification `V3` completed), and annotated the dead HTTP 404 Kaggle notebook URL in `reports/state-of-the-art-review.md`.

---

## 7. External Citation and URL Verification Table

All `108` unique external HTTP(S) URLs across code, reports, templates, and docs were checked programmatically ([`results/audit/offline_audit.json`](../../results/audit/offline_audit.json)), and primary academic citations were verified against live upstream records (`104` HTTP 2xx/3xx, `2` bot-gated valid academic hosts, `1` URL prefix constant, `1` dead HTTP 404 Kaggle notebook URL annotated and removed):

| Reference / Resource | Source URL | Role in Study | HTTP Check | Attribution & Fidelity |
|---|---|---|---|---|
| Ha et al. (2016) *HyperNetworks* | `https://arxiv.org/abs/1609.09106` | Foundational hypernetwork concept | `200 OK` | Accurate |
| Lutati & Wolf (2021) *HyperHyperNetworks* (ICML) | `https://proceedings.mlr.press/v139/lutati21a.html` | Prior nested hypernetwork terminology | `200 OK` | Accurate |
| Zhou (2026) *Universal Hypernetworks* | `https://arxiv.org/abs/2604.02215` | Per-level initialization statistics adaptation | `200 OK` | Adaptation explicitly disclosed |
| Irie et al. (2021) *Recurrent Fast Weight Programmers* | `https://arxiv.org/abs/2106.06295` | Hierarchical fast-weight precedent | `200 OK` | Accurate |
| Schmidhuber (1992) *Fast-Weight Memories* | `https://people.idsia.ch/~juergen/fastweights/` | Fast-weight origin | `200 OK` | Accurate |
| Liao, Liu & Tegmark (2023) *Interpretable HNs* | `https://arxiv.org/abs/2312.03051` | Prior hyperhypernetwork work | `200 OK` | Accurate |
| von Oswald et al. (2019) *Chunked HNs* | `https://arxiv.org/abs/1906.00695` | Chunked MLP hypernetwork design | `200 OK` | Matches `hypnettorch` docs |
| Schürholt et al. (2022) *Hyper-Representations* | `https://arxiv.org/abs/2209.14733` | Layer-wise variance-normalized MSE (eq. 2) | `200 OK` | Accurate |
| Knyazev et al. (2026) *Theta* + Weight Space Labs | `https://arxiv.org/abs/2612.25075` · `https://weightspacelabs.ai/theta/` | Weight-space reconstruction motivation | `200 OK` | Accurate |
| Ainsworth et al. (2022) *Git Re-Basin* | `https://arxiv.org/abs/2209.04836` | Permutation invariance vs parameter MSE | `200 OK` | Accurate |
| Eldan & Li (2023) *TinyStories* + pinned Parquet | `https://arxiv.org/abs/2305.07759` · HF `f54c09fd...` | Benchmark corpus & pinned revision | `200 OK` | Verified exact commit SHA |
| Su et al. (2021) *RoFormer (RoPE)* | `https://arxiv.org/abs/2104.09864` | Rotary embeddings (`base=10000`) | `200 OK` | Added to `paper.pdf` refs [22] |
| Zhang & Sennrich (2019) *RMSNorm* | `https://arxiv.org/abs/1910.07467` | Pre-RMSNorm (`eps=1e-5`) | `200 OK` | Added to `paper.pdf` refs [23] |
| Hendrycks & Gimpel (2016) *GELU* | `https://arxiv.org/abs/1606.08415` | Decoder FFN nonlinearity | `200 OK` | Added to `paper.pdf` refs [24] |
| Cho et al. (2014) *GRU* | `https://arxiv.org/abs/1406.1078` | Prompt/prefix recurrent encoder | `200 OK` | Added to `paper.pdf` refs [25] |
| Elfwing, Uchibe & Doya (2018) *SiLU* | `https://arxiv.org/abs/1702.03118` | Generator MLP activation (`SiLU(u)-SiLU(-u)=u`) | `200 OK` | Added to `paper.pdf` refs [26] |
| Kingma & Ba (2014) *Adam* & Loshchilov & Hutter (2019) *AdamW* | `https://arxiv.org/abs/1412.6980` · `https://arxiv.org/abs/1711.05101` | Optimizer & decoupled weight decay | `200 OK` | Added AdamW to `paper.pdf` refs [27] |
| Melis et al. (2017) & Lones (2021) *ML Pitfalls* | `https://arxiv.org/abs/1707.05589` · `https://arxiv.org/abs/2108.02497` | Equal tuning & evaluation hygiene | `200 OK` | Accurate |
| Xiao et al. (2008) *Near-Duplicate Detection* | `https://doi.org/10.1145/1367497.1367516` | Exact/5-word Jaccard deduplication | `403` (ACM bot gate) | Valid WWW 2008 paper |
| LessWrong Research Process Post | `https://www.lesswrong.com/posts/...` | Methodology reference | `429` (rate limit) | Valid reference |
| Kaggle TinyStories NanoGPT Notebook | `https://www.kaggle.com/code/pitchet2/tiny-stories-with-nanogpt/notebook` | SOTA review note | **`404`** | **Dead hyperlink removed & annotated** in [`reports/state-of-the-art-review.md`](../state-of-the-art-review.md) |

---

## 8. NeurIPS Reviewer Assessment

### Strengths
1. **Unusually strong experimental discipline:** True pre-execution git registration across all four phases (`original`, `init`, `tuning`, `extension`), SHA-256 lineage verification of every checkpoint and score array, paired story-level sufficient statistics, and one-command artifact regeneration.
2. **Clean negative primary result:** The paper honestly reports that adding a second full-weight chunked generator hurts held-out NLL across every conditioning schedule, after equal dev-set LR tuning, after an upward grid extension, and now on an untouched 2,048-story holdout (`V3`).
3. **Genuine causal controls:** Prompt swaps, prefix swaps, weight-noise perturbations, matched initialization, and now constant-prompt dense ablation (`V2`), norm-decay control (`V5a`), and unshared-seed tuned reconstruction (`V4b`).

### Weaknesses and Remaining Limitations
1. **Scale and domain scope:** The primary decoder has `229,696` parameters (`2` blocks, width `64`, `1,024`-token BPE, `128`-token context) trained on `65,536` synthetic TinyStories for `2,048` updates. All greedy 96-token continuations have `0%` EOS termination and `14%–56%` repeated trigrams. Results cannot be extrapolated to frontier-scale language models or natural corpora without further scaling.
2. **Low-LR `Direct` vs `Direct · matched` seed sensitivity (`V1`/`V1b`):** While irrelevant at the tuned optimum (`lr = 0.032`, `p = 0.473`) and absent on fresh seeds `100–111` at step 200 (`-0.0016`, `5/12`), full 2,048-step runs on `s = 100..111` were not run after the step-200 bisect ruled out a systematic bias.
3. **Per-token arms remain untuned:** Only prompt, static, and dense families received equal LR sweeps; per-token (`60–65`) was tested only at `lr = 0.001` due to compute cost.
4. **Dense multi-seed grid:** `V2` extended dense 1-gen and 2-gen to 3 seeds at `lr = 0.008`, showing dense 1-gen beats Direct via genuine prompt conditioning, but a full multi-seed LR sweep for dense (and deeper investigation of why dense 2-gen seed 2 beat dense 1-gen while seed 1 stayed nearly static) remains valuable future work.

### Final Recommendation
With the empirical corrections from `V1–V5`, `V1b`, and `V4b` integrated into `README.md`, `paper.pdf` (Appendix F), `docs/`, and the Hugging Face model card, the repository meets high NeurIPS reproducibility and scientific integrity standards.
