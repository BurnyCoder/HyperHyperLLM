# Run 01 · Prompt-conditioned HyperHyperLLM

17 December 2026 · [Reviewed snapshot](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/tree/bd5b931c7d9b114f7873edf9e930ceff927f40f3) · [Preregistration](../preregistration.md)

**Decision.** The seed-zero chain learned to predict continuations. Proceed with the registered comparisons. This run alone cannot establish an advantage from the second generator. This review independently recomputed metrics from saved arrays without running a model.

## Training and data checks

- The [training record](../../results/01/train.json) matched the [design](../../design.json), all five local checkpoint hashes and the final export. At update 1 the pre-clipping gradient norm for Network 1 was 2.9431. The loss gradients on generated Networks 2 and 3 had norms 0.6692 and 0.9771. All ten recorded traces were finite and positive. The [zero-initialized conditioning projection](../../src/hyperhyperllm/model.py) initially blocks the gradient into the prompt embedding and GRU. A positive aggregate norm does not establish that every parameter received a gradient.
- I verified the [manifest](../../results/data.json) against the tokenizer, sorted story identities and window files. No identity or complete token window repeated across the selected data. The [training loop](../../src/hyperhyperllm/train.py) used 2,048 updates of 32 stories. Counting non-padding targets at positions 32–127 yielded the recorded 6,283,883 targets. Monitoring used only the first 32 development stories, with 3,072 targets. Their negative log likelihood (NLL) fell from 7.41977 to 3.07114 nats per token.

## Held-out checks

All five [score archives](../../results/01/) matched the [evaluation hashes and summaries](../../results/01/eval.json). Each story count matched its actual non-padding targets, totaling 196,252 across 2,048 stories. Dividing summed losses and correct predictions by that total and exponentiating NLL reproduced the reported metrics.

| Endpoint | NLL | Perplexity | Correct targets |
|---|---:|---:|---:|
| [Trained](../../results/01/E09.0.npz) | 3.074304 | 21.635 | 66,362 |
| [Untrained](../../results/01/E10.0.npz) | 7.410134 | 1,652.649 | 247 |
| [Prompt swap](../../results/01/E11.0.npz) | 3.075799 | 21.667 | 66,376 |
| [Network 2 noise](../../results/01/E13.0.npz) | 3.078316 | 21.722 | 66,225 |
| [Network 3 noise](../../results/01/E13.1.npz) | 3.076705 | 21.687 | 66,244 |

An independent 10,000-draw PCG64 bootstrap reproduced all [intervention intervals](../../results/analysis.json), resampling adjacent donor pairs for swaps and stories for noise. Swapping the generator prompts raised NLL by 0.001495 nats/token (95% interval 0.001115 to 0.001875), yet produced 14 more correct predictions. This small, metric-dependent effect supports sensitivity to prompt assignment. The intervals condition on this model and fixed perturbations, with no multiple-testing adjustment.

The three [greedy examples](../../results/01/eval.json) matched the development prompts and references. All reached the 96-token cap without EOS and repeated 30–35% of their trigrams. Coherence remains unestablished. I also reproduced latency medians and 95th percentiles from the saved traces and visually inspected all 11 [paper pages at publication](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/bd5b931c7d9b114f7873edf9e930ceff927f40f3/reports/paper.pdf). The pilot scores, curve, excerpts and pending comparisons were readable.
