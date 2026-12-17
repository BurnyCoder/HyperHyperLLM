# Publication review

## Can readers tell which model won?

At the [registered learning rate](../preregistration.md), the prompt model with two generators had higher next-token loss than the one-generator model and both directly trained Transformers on every training seed. The [opening table](../../README.md#results-across-three-training-seeds) links each cell group to the fitted models. The [paired analysis](../../results/analysis.json) uses the same held-out stories for both sides. The matched direct model started with the generated decoder’s initial weights. It had the lowest mean loss in this comparison.

The [bigram result](../../results/02/eval.json) answers a different question. A model that uses the whole opening outperformed a count model that sees only the last token. This comparison alone cannot establish that the second generator helped. The [prefix swaps](../progress.md#token-conditioning-swaps) test sensitivity to generator input when regenerating weights at every token. They do not measure story coherence.

## What could reverse the interpretation?

- **Tuning budget.** Compare [the original fit](../../results/01/eval.json) with [the higher-rate fit](../../results/14/eval.json) at the same seed. The latter had lower loss than the baseline fits at their original settings. The [sweep](10-sensitivity.md) covered the two-generator models only. A fair follow-up would tune each method on development stories with equal budgets and test the selected settings on fresh held-out stories.
- **Compute.** The original prompt comparison matched story exposure and decoder size. It did not match all optimized parameters or wall time. Compare the [run ledger](../progress.md) before attributing the difference to depth.
- **Uncertainty.** The paired bootstrap estimates variation from sampling stories with the trained checkpoints held fixed. The seed differences in [the paper](../paper.pdf) show training variation separately. An interval over stories cannot predict how much a new fit will vary.
- **Reconstruction.** The [initialization analysis](../../results/initialization.json) shows why unusually close weight recovery needs a control for shared starting values. The [assignment interventions](05-initialization.md) are post hoc. The staged test concerns known targets.

## Checks on the release

I checked the saved story counts, summed losses and correct-token counts against the [individual evaluations](../../results/), separating timing endpoints from score archives. I recomputed the signed contrasts and paired intervals and checked loss increases on the common target positions for the prefix swaps. The underlying score files and decision rules are unchanged.

Run `uv run hyperhyperllm report` to build the public tables, charts and paper. Run `uv run pytest -q` to check the [comparison rules](../../tests/test_baseline.py), [README](../../tests/test_readme.py) and [paper](../../tests/test_paper.py). The review also compared all original README image references, link destinations and full example blocks with the [previous release](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/tree/3aa10a5b294f20a1edc46ebe074d24a62fef6791). The [GIF](../../docs/evidence.gif) and [video](../../docs/evidence.mp4) retain the first-seed results. The [interactive comparison](https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/) shows each seed and the mean separately.
