# Initialization crossover · Runs 74–81

17 December 2026 · [Post hoc amendment](../amendment-initialization.md) · [Original reconstruction review](04-reconstruction.md) · [Cell scores and paired estimates](../../results/analysis.json)

Each cell reports held-out continuation negative log likelihood (NLL) in nats per target token. The difference is the bold assignment's NLL minus the mean of the other two in the same row. Negative values favor the designated assignment.

## Inner generator

**The lower language loss followed the matching draw across all three targets.** Each stage 2 hypernetwork (HN) learned to reconstruct one frozen decoder. For each decoder, reusing its initial random draws gave lower held-out loss than either alternative. B and C showed the same direction as A despite their poorer original reconstructions.

I independently applied the [decoder's initialization scales and offsets](../../src/hyperhyperllm/model.py) to the raw initial HN codes. For each of the nine fits, all 229,696 coordinates equaled the step-zero decoder weights for the corresponding seed. The other two decoders had zero exact matches at corresponding positions. Both initial projection matrices were identical across all nine fits. This check identifies the random draws. Computing a decoder from the HN also requires the projections and nonlinear activation.

|Frozen decoder|Code seed 0|Code seed 1|Code seed 2|Matching draw difference [95% interval]|
|---|---:|---:|---:|---:|
|[A · 02](../../results/02/train.json)|**[2.925932](../../results/15/E05.0.npz)**|[2.976731](../../results/74/E05.0.npz)|[2.968039](../../results/77/E05.0.npz)|−0.046453 [−0.047488, −0.045405]|
|[B · 06](../../results/06/train.json)|[2.968722](../../results/16/E05.0.npz)|**[2.917801](../../results/75/E05.0.npz)**|[2.965345](../../results/78/E05.0.npz)|−0.049233 [−0.050277, −0.048167]|
|[C · 10](../../results/10/train.json)|[2.959568](../../results/17/E05.0.npz)|[2.961569](../../results/76/E05.0.npz)|**[2.911319](../../results/79/E05.0.npz)**|−0.049249 [−0.050400, −0.048086]|
|Mean difference||||**−0.048312 [−0.048957, −0.047654]**|

## Outer generator

**Block 0 helped on average, with opposite results for C.** A and B had their lowest loss when assigned block 0. For C, block 0 beat the +1 rotation but lost to the original assignment by enough to make its difference positive. The interval for C contradicts consistent transfer under the amendment's rule.

The outer hyperhypernetwork (HHN) always targeted the same three fitted HNs in order. All three HNs shared the same initial codes. Only the original first block began with those codes, so the designated comparison concerns receiving block 0. No block uniquely matched a target.

|Frozen HN|Original · 18|Roll +1 · 80|Roll +2 · 81|Block 0 difference [95% interval]|
|---|---:|---:|---:|---:|
|[A · 15](../../results/15/train.json)|**[3.057347](../../results/18/E06.0.npz)**|[3.127393](../../results/80/E06.0.npz)|[3.190241](../../results/81/E06.0.npz)|−0.101470 [−0.104672, −0.098297]|
|[B · 16](../../results/16/train.json)|[4.592089](../../results/18/E06.1.npz)|**[4.236461](../../results/80/E06.1.npz)**|[4.728779](../../results/81/E06.1.npz)|−0.423973 [−0.432202, −0.415629]|
|[C · 17](../../results/17/train.json)|[3.895240](../../results/18/E06.2.npz)|[5.064761](../../results/80/E06.2.npz)|**[4.783377](../../results/81/E06.2.npz)**|+0.303376 [+0.291940, +0.314776]|
|Mean difference||||**−0.074022 [−0.078560, −0.069475]**|

The initial blocks in target order were exactly (0,1,2), (2,0,1) and (1,2,0). Both initial projection matrices were identical across the three fits. Each rotation changes all assignments together, and targets share trainable projections. These contrasts cannot isolate the effect of replacing one block while holding the others fixed.

## Audit procedure

I checked 15 pairs of frozen [initial and final tensors](https://huggingface.co/BurnyCoder/HyperHyperLLM/tree/main/runs) and 21 score files without running any models. I verified the SHA-256 commitments for the [tokenizer, ordered story identifiers and token windows](../../results/data.json), checkpoint identities and every parent link. The per-story counts matched non-padding targets at positions 32–127, totaling 196,252 across 2,048 stories.

I independently recalculated each cell's token-weighted NLL on 10,000 paired whole-story resamples using PCG64 seed 20261217, then computed the three differences and their equally weighted mean on each draw. All cell losses, differences and interval endpoints matched the published analysis within 10⁻¹².

The intervention changed initial codes before fitting. Only these fixed draws and trained targets were compared. The unadjusted 95% percentile intervals measure story uncertainty conditional on those fits. They exclude training variation and post hoc hypothesis selection. The original preservation test still failed. These results establish neither a general benefit across unseen checkpoints nor a gain for end-to-end prompt conditioning.
