# Post hoc registration · Initialization in staged weight reconstruction

17 December 2026 · HyperHyperLLM · Libor “Burny” Burian · Hypercurious Lab

**Registered after inspecting runs 15–18 and before training runs 74–81.** The [original preregistration](preregistration.md), [run ledger](runs.md), checkpoints, failures and analyses remain in force. This amendment adds two descriptive controls. The original preservation test failed on all three targets. That finding stands regardless of the new results.

## What motivated these controls?

The [reconstruction review](reviews/04-reconstruction.md) found much less degradation for target A than for B or C. The [initialization audit](../results/initialization.json) identified two possible reasons. First, the initial code table shared by the three hypernetworks contains the same standard-normal draws used to initialize direct decoder A. Second, the outer generator's first block starts with the shared hypernetwork code draws, and A received that block. The projections also affect the generated weights. Reusing the random draws does not imply that the untrained outputs reproduce a trained model.

Does a target's loss improve when the initial codes move to that target? If A is intrinsically easier to reconstruct, it may retain lower loss across assignments. If shared random draws matter, a benefit should follow the designated assignment within targets. Both mechanisms may operate.

## Assignment and timing

Insert **74 → 75 → 76 → 77 → 78 → 79 → 80 → 81** after 18 and before 19 in the [execution order](../design.json). These are eight new fits and twelve new scored endpoints. Keep 15–18 exactly as observed. The two controls change only the initial code values or their assignment. This leaves the general learning-rate and duration checks (13, 14, 45, 58, 59, 66, 67) after all methods and the original seed sensitivity runs last. Keep the one-week local budget.

### Stage 2 · Cross initial code draws with frozen decoders

Each hypernetwork (HN) generates all the weights of one direct decoder. The two factors are the frozen decoder and the initial code draw. Use every combination once, following the [NIST three-level full factorial layout](https://itl.nist.gov/div898/handbook/pri/section3/pri339.htm). The levels are labels. Each cell below gives a run ID. Bold indicates the code seed equal to the direct decoder's initialization seed.

|Code seed|A · decoder 02, seed 0|B · decoder 06, seed 1|C · decoder 10, seed 2|
|---|---:|---:|---:|
|0 · existing|**15**|16|17|
|1 · new|74|**75**|76|
|2 · new|77|78|**79**|

Start each HN with the seed-0 [generator](../src/hyperhyperllm/model.py) used in 15–17. For each new row draw only the initial code table using a separate CPU random generator seeded with the stated code seed. Use the original table shape and normal scale of 1/8. Reuse that draw across columns. Keep both seed-0 projection tensors identical at initialization. They and the codes remain trainable. The decoder checkpoint and its training history stay fixed within each column. The assignment changes no data order.

### Stage 3 · Rotate initial code blocks among frozen hypernetworks

The hyperhypernetwork (HHN) reconstructs the same ordered triple of frozen HNs in every fit. Label the original seed-0 code blocks by their zero-based indices. Rotate the target axis of the initial table by the stated positive shift, leaving the projections and target order unchanged. The entries below are **block indices**, with the designated first block in bold.

|Run|Shift|A · HN 15|B · HN 16|C · HN 17|
|---|---:|---:|---:|---:|
|18 · existing|+0|**0**|1|2|
|80 · new|+1|2|**0**|1|
|81 · new|+2|1|2|**0**|

Each block appears once per fit and once per target, as in the [NIST cyclic Latin square](https://itl.nist.gov/div898/handbook/pri/section3/pri3321.htm). The assignment is deterministic. All three original HNs started identically, so “matching” here means **receiving block 0**. There is no unique source-specific block for each HN. Runs 80 and 81 keep parents 15, 16 and 17 even if a different HN scores better. Each rotation changes all three assignments together, and targets share projections during training. These data cannot isolate a single block's effect independently of the other assignments.

## Run matrix and resource forecast

Use the [original staged training procedure](../src/hyperhyperllm/train.py) in each fit. Regress the complete frozen final weight vectors using normalized mean squared error, hidden width 64, chunks of 32 values and 4,096 full-target updates. Keep AdamW with peak learning rate 0.001, zero weight decay, 5% warm-up, cosine decay and gradient norm clipping at one. Use the final checkpoint. No language loss enters the regression. Score only the listed [evaluation endpoints](../src/hyperhyperllm/evaluate.py) for the new runs, with the original continuation mask and held-out [story order](../results/data.json). E06.0–2 means the three separate endpoints E06.0, E06.1 and E06.2, in A, B, C order.

|Run|Frozen target(s)|Initialization|Endpoint(s)|Train min|Eval min|Queue min|Queue h|Resource reference|
|---|---|---|---|---:|---:|---:|---:|---|
|74|02|Code seed 1|E05.0|0.28|0.14|1.18|0.020|15|
|75|06|Code seed 1|E05.0|0.40|0.17|1.38|0.023|16|
|76|10|Code seed 1|E05.0|0.36|0.15|1.32|0.022|17|
|77|02|Code seed 2|E05.0|0.28|0.14|1.18|0.020|15|
|78|06|Code seed 2|E05.0|0.40|0.17|1.38|0.023|16|
|79|10|Code seed 2|E05.0|0.36|0.15|1.32|0.022|17|
|80|15, 16, 17|Shift +1|E06.0–2|0.45|0.50|1.80|0.030|18|
|81|15, 16, 17|Shift +2|E06.0–2|0.45|0.50|1.80|0.030|18|

Forecast the training time from the corresponding reference's recorded seconds. For evaluation subtract all E07 and E20 endpoint seconds from that reference's total evaluation seconds. This retains setup and sampling. For the queue estimate, subtract the same endpoints from the interval between training start and evaluation finish, then add the mean gap to the next start across transitions 15→16, 16→17 and 17→18. From the unrounded records this gives **4.88 minutes (0.081 hours)** of training and evaluation and **11.36 minutes (0.189 hours)** including typical launch and release delays. The queue estimate includes the compute time. Reviews, retries and variable network delays can extend it. No GPU rental is planned.

The following measurements provide planning estimates for the corresponding new runs. Each pair is **training / evaluation**. The original evaluations included extra controls and latency traces, so their utilization is a rough guide. The [monitor](../src/hyperhyperllm/runtime.py) reports sampled device-wide GPU and system-wide CPU utilization, peak PyTorch allocation, peak sampled device memory including other users, and peak sampled process-tree resident RAM.

|Reference records|GPU %|Tensor VRAM GiB|Device GiB|CPU %|RAM GiB|
|---|---:|---:|---:|---:|---:|
|15 [train](../results/15/train.json) · [eval](../results/15/eval.json)|7.5 / 6.9|0.045 / 0.091|2.10 / 2.36|23.6 / 23.9|1.67 / 1.79|
|16 [train](../results/16/train.json) · [eval](../results/16/eval.json)|10.6 / 11.8|0.045 / 0.091|2.30 / 2.15|23.0 / 26.3|1.67 / 1.79|
|17 [train](../results/17/train.json) · [eval](../results/17/eval.json)|11.0 / 13.6|0.045 / 0.091|2.19 / 2.15|26.0 / 26.7|1.67 / 1.79|
|18 [train](../results/18/train.json) · [eval](../results/18/eval.json)|11.9 / 12.6|0.068 / 0.095|2.27 / 2.33|25.0 / 29.0|1.67 / 1.80|

## Outcomes, predictions and falsification

Analyze the stages separately. In each table index the rows and columns from zero. Let L(r,i) be continuation negative log-likelihood (NLL) for row r and target i, in nats per valid token. Sum the losses over the same test stories and divide by the total number of valid targets. For the HN table, row r denotes the code seed. For the HHN table it denotes the shift. Both place the designated assignments on the diagonal.

For each target compute **d(i) = L(i,i) − [L(j,i) + L(k,i)] / 2**, where j and k are the other two rows. The stage margin is **[d(0) + d(1) + d(2)] / 3**. Each target has equal weight. In the first table this contrast balances all code seeds. In the second it compares block 0 with the average of blocks 1 and 2. A negative margin indicates lower loss with the designated assignment.

- **HN prediction.** Reusing the direct model's initialization draws reduces mean reconstruction NLL. A benefit that follows the draw should also appear for B and C when they receive seeds 1 and 2.
- **HHN prediction.** Assigning the first block reduces mean NLL. A transferable first-block benefit should also appear for B and C under shifts +1 and +2.

Report all nine cell losses, three target margins and the overall margin for each stage. Follow the [paired bootstrap](../src/hyperhyperllm/analysis.py) from the preregistration. Verify ordered story identities and token counts. Use 10,000 resamples of whole stories with replacement, NumPy PCG64 seed 20261217, reusing indices across cells. Recompute the token-weighted losses and margins on every draw. Report unadjusted two-sided 95% percentile intervals. Keep incomplete contrasts pending and disclose failed attempts.

For each stage an overall interval wholly below zero agrees with the directional prediction. An interval wholly above zero contradicts it. Otherwise the direction is unresolved. Apply the same rule to the target margins. A positive interval for B or C contradicts consistent transfer to both, even if the average is favorable. Report the pattern if only A benefits. Neither a favorable average nor a small weight error revises the original preservation verdict.

These are post hoc comparisons on already inspected test stories, conditional on the fitted checkpoints and fixed draws. Story intervals do not account for hypothesis selection, multiple comparisons or training variability. The two tables test different interventions. Neither establishes that the effect extends to fresh random draws, unseen model families or end-to-end prompt conditioning.
