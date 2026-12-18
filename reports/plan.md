# HyperHyperLLM | Study design

**17 December 2026 update** — After observing the first staged results, add [eight targeted initialization checks](amendment-initialization.md) immediately after 18. The original study below and its broader sensitivity order remain intact.
[Preregistration](preregistration.md) · [Run order and resources](runs.md) · [Literature](literature-review.md) · [State of the art](state-of-the-art-review.md) · [Standards](standardized-methods-review.md)

**Goal** — Train a generator that can produce every parameter of another generator, including the second network’s embeddings. That generated network must synthesize the entire language model. No independently trained decoder, adapter or base weights are allowed in the end-to-end chain. Study short English stories from scratch with one local GPU. No claim of novelty or superiority is assumed.

## Model contracts

```text
prompt → GRU in G₁ → all θ₂ → H₂ → all θ₃ → causal decoder → story
                                              ↑
                                    same visible text
loss → decoder weight gradients → generator weight gradients → AdamW on θ₁
```

Only Network 1 owns independently optimized parameters. Language-model loss propagates through all three networks using end-to-end backpropagation. With θ₂ = G₁(x,z₂), θ₃ = H₂(z₃), update θ₁ from (∂θ₂/∂θ₁)ᵀ(∂θ₃/∂θ₂)ᵀ∇θ₃L. The two generated vectors have gradients and no optimizer state. Recreate both on the next pass. z denotes each generator’s full set of chunk indices. Never detach, copy into Parameters or load generated values into a trainable module in this path. Use differentiable tensor operations and [strict functional calls](https://docs.pytorch.org/docs/stable/generated/torch.func.functional_call.html).

| Component | Architecture | Scalars |
|---|---|---:|
| G₁ static | chunk embeddings and bias-free 32→64→32 SiLU MLP | 237,888 |
| G₁ conditional | static plus 32-wide token embedding, GRU and projection | 279,040 |
| Generated H₂ | chunk embeddings plus 32→64→32 MLP | 233,792 |
| Generated decoder | two blocks, width 64, four heads, FF 256 | 229,696 |

Use an untied input and output vocabulary, RoPE, RMSNorm gains and bias-free projections. All embeddings, Q/K/V/O, feed-forward matrices, gains and output weights are generated. Initialize nonlinear generators to preserve activation variance, scale generated weights by type and verify matched logits. The large decoder uses four layers, width 128, FF 512 and four heads, with 1,049,728 decoder, 1,053,824 inner and 1,099,072 conditional outer parameters.

Prompt weights are materialized once. Static weights are shared for an update and reusable across prompts at inference. Per-token weights depend on the entire current prefix. At most 3,072 chains per update, 463,488 values per small chunked chain. Stream 32 chains per token and accumulate across up to 96 positions. Recomputing prefix lengths 32…127 costs 7,632 positions per story. Reduce concurrent chains on OOM, preserve the effective batch.

## Separate training

Train three original direct models A/B/C. Freeze each. Independently fit H₂ to each complete parameter vector. Freeze the three H₂ checkpoints. Fit one G₁ to their complete ordered parameter vectors with a target ID. Reconstruct in reverse using only G₁, its configuration and tokenizer. Measure each level in weight and output space. Standard H₂ has 7,178 chunks, G₁ has 7,306 per target and 705,472 optimized scalars across three IDs. Compare this with 689,088 directly stored decoder parameters before making any compression claim.

## Dense alternative

Prompt embedding and GRU → bias-free 32→8 → SiLU and fixed RMS normalization → 8→1,837,576 in a single projection. Split into A of shape 8×1 and B of shape 229,696×8. For constant input one, emit B RMSNorm(SiLU(A·1)) in one pass, calibrated by tensor type. No parameter indices, coordinate inputs, chunk embeddings or repeated output queries. Reduce prompt concurrency only. Compare against a one-generator 32→64→229,696 model with 14,741,696 optimized parameters versus 14,739,968 for two levels. Document the narrow bottleneck and inspect the centered singular spectrum across prompts.

## Delivery and safeguards

Use uv, a local environment, private timestamped logs, local restart state and atomic snapshots. Publish public code and papers via GitHub branches and merged PRs, sanitized results, Pages, and safetensors under one BurnyCoder Hub collection. Publish after each training and evaluation. Preserve failed attempts. Audit before training and at scientific milestones. Regenerate tables and figures from raw records. Include accessible diagrams, examples, poster, social summary, paper, live local dashboard, progress and independent reviews. Follow the run order even if day estimates drift. The 42 method runs precede seven deferred sensitivity runs and 24 additional seed runs. The optional scaling run precedes dense generation.

## Future work

- [x] *(Done: the [grid extension](amendment-tuning-extension.md), runs 147–170; every tuned arm now has an interior optimum (token-conditioned arms were not tuned), [review 15](reviews/15-extension-review.md).)* Extend the learning-rate grid above 0.016 for the one-generator and direct arms, whose selected rates sat at the grid edge ([tuning review](reviews/14-tuning-review.md)).
- [ ] Tune the per-token arms, which were too slow for the 2-hour tuning budget.
- [x] *(Done: [independent audit V3](reviews/16-independent-audit.md) re-scored ten registered, tuned, extended and tuned-dense contrasts on 2,048 previously unused validation stories; nine kept their sign and seven had both story and seed intervals excluding 0. The registered static, per-token and dense contrasts were not re-scored ([fact-check](reviews/17-independent-fact-check.md)).)* Re-test the tuned comparison on a fresh test split, since the current test stories were reused for exploratory choices.
- [ ] Test whether stronger prompt dependence (higher rates, longer prompts, prompt-only decoders) changes the depth ranking. Prompt-swap effects grew with the learning rate across the tuning grid.
- [ ] Tune more than the peak learning rate (warm-up, weight decay, batch size) with equal budgets per arm, following [Dodge et al.](https://arxiv.org/abs/1909.03004).
- [ ] Try Transformers at every network level, preserving complete weight generation.
- [ ] Train bigger models on more diverse data and longer contexts.
- [ ] Study n-hypernetworks for arbitrary n, from a direct model at n=0 to n consecutive complete generators, using both training strategies.
- [ ] Try images, audio, speech, music, video, time series and multimodal tasks.
- [ ] Evaluate open-weight and frontier LLMs under common prompts and comparable decoding. Use bits per byte where target probabilities exist. Report quality, consistency, cost, latency, memory, model versions and contamination separately from matched training.
