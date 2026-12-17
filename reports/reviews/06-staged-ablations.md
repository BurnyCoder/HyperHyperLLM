# What survived two rounds of weight reconstruction?

17 December 2026 · [Protocol](../preregistration.md) · [Run definitions](../runs.md) · [Original test](04-reconstruction.md) · [Initialization check](05-initialization.md)

**A better reconstruction at the first stage did not guarantee a better language model at the second.** Widening the inner generator improved the point estimates for all three decoders. After the outer generator reconstructed these wider generators, the loss for C rose enough to outweigh the gains for A and B. Widening only the outer generator reduced mean loss, but all three targets still exceeded the original preservation limit in point estimates. The [registered preservation test](../../results/analysis.json) remains negative. These descriptive comparisons do not change the remaining runs.

### First reconstruction

Each inner generator learned the weights of one independently trained decoder, [A](../../results/02/eval.json), [B](../../results/06/eval.json) or [C](../../results/10/eval.json). Values are held-out negative log likelihood in nats per target token. Lower means higher probability assigned to the actual story continuation. The reference [objective](../../src/hyperhyperllm/train.py) scales squared error by each tensor's variance. Raw mean squared error (MSE) omits this scaling. The cosine variant adds a penalty for the angle between weight vectors.

|Fit|Parameters per generator|A|B|C|
|---|---:|---:|---:|---:|
|Reference|233792|[15](../../results/15/eval.json) · 2.9259|[16](../../results/16/eval.json) · 2.9687|[17](../../results/17/eval.json) · 2.9596|
|Raw MSE|233792|[19](../../results/19/eval.json) · 2.9268|[20](../../results/20/eval.json) · 2.9780|[21](../../results/21/eval.json) · 2.9698|
|Add cosine|233792|[24](../../results/24/eval.json) · 2.9260|[25](../../results/25/eval.json) · 2.9649|[26](../../results/26/eval.json) · 2.9538|
|Width 128|237888|[29](../../results/29/eval.json) · 2.9258|[30](../../results/30/eval.json) · 2.9341|[31](../../results/31/eval.json) · 2.9252|
|Chunk 64|120992|[34](../../results/34/eval.json) · 5.2165|[35](../../results/35/eval.json) · 5.1517|[36](../../results/36/eval.json) · 5.4015|

### Second reconstruction

The outer generator learned to produce the complete weights of the fitted inner generators. “Inside” changes the inner fits only. “Outside” changes only the outer fit on the original three inner generators. Parameters count the independently optimized outer network. A dash in a target column means the target was excluded. The average gives equal weight to included targets.

|Run and change|Parameters|A|B|C|Mean|Mean difference from 18 [95% interval]|
|---|---:|---:|---:|---:|---:|---:|
|[18](../../results/18/eval.json) · Reference|705,472|3.0573|4.5921|3.8952|3.8482|—|
|[22](../../results/22/eval.json) · Raw MSE inside|705,472|3.0028|3.7639|3.9135|3.5601|-0.2882 [-0.2928, -0.2835]|
|[23](../../results/23/eval.json) · Raw MSE outside|705,472|3.0449|3.9642|3.8365|3.6152|-0.2330 [-0.2365, -0.2296]|
|[27](../../results/27/eval.json) · Add cosine inside|705,472|3.0245|4.5267|3.9848|3.8453|-0.0029 [-0.0072, +0.0016]|
|[28](../../results/28/eval.json) · Add cosine outside|705,472|3.0471|4.5202|3.8947|3.8207|-0.0276 [-0.0308, -0.0243]|
|[32](../../results/32/eval.json) · Width 128 inside|717,760|2.9953|4.3366|4.9650|4.0990|+0.2507 [+0.2454, +0.2562]|
|[33](../../results/33/eval.json) · Width 128 outside|709,568|3.0284|3.6406|3.8579|3.5089|-0.3393 [-0.3436, -0.3349]|
|[37](../../results/37/eval.json) · Chunk 64 inside|367,072|5.9388|5.5898|6.2819|5.9368|+2.0886 [+2.0777, +2.0995]|
|[38](../../results/38/eval.json) · Chunk 64 outside|356,832|7.3221|9.0216|9.2485|8.5308|+4.6825 [+4.6684, +4.6966]|
|[39](../../results/39/eval.json) · A only|237,888|2.9485|—|—|2.9485|—|
|[40](../../results/40/eval.json) · B only|237,888|—|4.0941|—|4.0941|—|
|[41](../../results/41/eval.json) · C only|237,888|—|—|3.8099|3.8099|—|
|[42](../../results/42/eval.json) · A and B|471,680|2.9602|3.4376|—|3.1989|—|
|[43](../../results/43/eval.json) · A and C|471,680|2.9437|—|3.2881|3.1159|—|
|[44](../../results/44/eval.json) · B and C|471,680|—|4.5617|4.3124|4.4371|—|

Raw MSE inside slightly hurt each inner generator's predictive performance, yet the final mean improved, driven mostly by B. The cosine penalty inside gave a mean difference compatible with zero. Larger chunks reduced the parameter count and severely degraded prediction at either level. In [run 38](../../results/38/eval.json), the original with the smallest reported KL divergence to the reconstruction was A even for B and C. This is a failure of identity discrimination. I checked the stored divergences against the intended IDs. The archives do not include the full probability vectors for an independent recomputation.

### Checks and limits

* **Identity and target count.** The suffix in each E06 score file indexes the ordered local parent list. For example, [44.0](../../results/44/E06.0.npz) is B and [44.1](../../results/44/E06.1.npz) is C. In all six subset fits the closest original by reported KL matched the intended identity. B did better paired with A than alone or paired with C. The number of targets alone cannot explain this pattern. The [generator](../../src/hyperhyperllm/model.py) draws codes before projections. In the saved initializations, subsets of the same size shared their starting tensors, and smaller subsets used the leading code blocks of run 18. Both projection matrices differed from run 18. Capacity, target composition, code assignment and the variance used for weighting also change. No pooled effect of target count is claimed.
* **Data and lineage.** I matched the direct, inner and outer runs to the design, frozen parent hashes and local exports. I verified the split commitments, tokenizer, score digests and per-story target counts against the [data manifest](../../results/data.json) and prepared windows. Token-weighted means recomputed from the individual score archives agreed with the evaluation records. The public [Hub](https://huggingface.co/BurnyCoder/HyperHyperLLM/tree/main/runs) listed matching final checkpoint hashes through this phase.
* **Uncertainty.** The final column is a descriptive follow-up for complete three-target panels. For each story, average the three loss sum differences from the corresponding targets in run 18. Apply the [paired story bootstrap](../../src/hyperhyperllm/analysis.py) to this numerator and its common valid-token count. An independent computation using resampled story multiplicities yielded the same displayed intervals. The intervals are unadjusted, conditional on these fits, and exclude variation from retraining. The held-out sample tests new stories with known weight targets. No unseen checkpoint was reconstructed.

Reproduce both tables from the published score files with `uv run python scripts/staged_tables.py`. The [script](../../scripts/staged_tables.py) only reads saved results.
