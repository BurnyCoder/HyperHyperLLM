# Reproducing HyperHyperLLM

Run from the root of a clone. Use [uv](https://docs.astral.sh/uv/) with Python 3.12 and a CUDA 13.2-compatible NVIDIA driver on Windows or Linux for the [registered runs](../pyproject.toml). Small checks can run on CPU. The first sync downloads a large GPU wheel. To try a released model without training, run `uv sync --frozen` and skip to [generation from a release](#generation-from-a-release).

## Read the comparison

The [opening table](../README.md#results-across-three-training-seeds) compares the same decoder size and story exposure at the registered learning rate. In the [explorer](https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/), select a seed to see an individual training run. The matched direct Transformer starts from the same decoder weights as HyperHyperLLM. Lower loss means the model assigned more probability to the actual next tokens.

The [paired intervals](../results/analysis.json) describe uncertainty across test stories with the fitted models held fixed. In the registered [learning-rate sensitivity runs](../reports/reviews/10-sensitivity.md) (0.0005 and 0.002 on seed 0), only the two-generator models received other rates, and at 0.002 they pulled ahead on seed 0; when the four primary arms later received equal development-set learning-rate tuning ([tuning amendment](../reports/amendment-tuning.md) and [grid extension](../reports/amendment-tuning-extension.md)), one generator and both direct Transformers again beat HyperHyperLLM across all three seeds. See the [independent scientific audit](../reports/reviews/16-independent-audit.md), the [CPU-only fact-check](../reports/reviews/17-independent-fact-check.md), which corrects some of its wording, and [publication review](../reports/reviews/12-publication.md) for full verification details.

## Keep local records separate

A clone includes published [measurements](../results/). The training and evaluation commands can reuse completed runs. Set both directories **before preparing data** so that a published record cannot stand in for local work. For a fresh clone, copy the example to persist these settings across terminals.

```powershell
uv sync --frozen
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

The [example](../.env.example) uses the settings below. If you already have a `.env`, edit it or set these overrides in each PowerShell session. Environment variables take precedence over the file.

```powershell
$env:HH_HOME = '.private/reproduction-state'
$env:HH_RESULTS = '.private/reproduction'
```

- `HH_HOME` holds the prepared windows, tokenizer, checkpoints and restart state. The [data loader](../src/hyperhyperllm/data.py) caches source Parquet shards in `shared/TinyStories` beside this directory. Set `TINYSTORIES_DIR` to share a download cache across clones. The loader appends the pinned dataset revision.
- `HH_RESULTS` selects the data manifest copy, run records and evaluation arrays. With the example settings, run 01 writes `.private/reproduction/01/train.json` and `.private/reproduction/01/eval.json`. Without an override, [the default](../src/hyperhyperllm/study.py) is the repository's `results/`.
- Keep both paths unchanged to resume. Choose **two new, unused paths** to start over, including when a previous run already occupies the example paths. Private terminal logs and live events stay under `logs/` in this checkout.

## Train and monitor the prompt model

Run these commands in the first terminal.

```powershell
uv run pytest -q
uv run hyperhyperllm prepare
uv run hyperhyperllm dashboard
```

Open [the local dashboard](http://127.0.0.1:8765). In a second terminal at the same repository root, use the same environment settings and run the prompt model.

```powershell
uv run hyperhyperllm train --run 01
uv run hyperhyperllm evaluate --run 01
uv run hyperhyperllm generate --run 01 --prompt "Once upon a time"
uv run hyperhyperllm status
```

[Training](../src/hyperhyperllm/train.py) automatically resumes from a trusted local restart, including optimizer moments, random generator states, schedule position and the stream cursor. Never put an untrusted file into this folder. Pass `--micro 8` to reduce concurrent prompts on a small GPU. The story batch size stays fixed.

The local run monitor reads the most recent training or evaluation event. Check its timestamp if progress stalls. The experiment ledger comes from the last generated `docs/study.json` snapshot. Use `status` for current local records. Stop the local server with Ctrl+C. Public Pages serves released measurements only.

**Optional report generation changes tracked files.** Run `uv run hyperhyperllm report` in a dedicated reproduction checkout to refresh the ledger, plots, paper, README and reports from your selected records. `HH_RESULTS` redirects measurements only. [Report generation](../src/hyperhyperllm/report.py) still writes to the checkout, and links in generated documents assume the published `results/` layout.

## Registered variants

See [the original order](../reports/runs.md) and the amended queue in [`design.json`](../design.json) (`order`) before running comparisons. The [CLI](../src/hyperhyperllm/cli.py) accepts a permanent ID with `--run`. Direct training is 02, matched initialization is 03 and the prompt model with one generator is 04. Train and evaluate each ID separately for matched comparisons.

### Staged reconstruction

Train the direct models first. Evaluate each original so the paired preservation analysis has all three references. Next fit generators to the frozen decoder weights, then fit the outer generator to those frozen generators. The staged training commands reuse completed originals in your selected directories.

```powershell
uv run hyperhyperllm staged train-llms
foreach ($id in '02','06','10') { uv run hyperhyperllm evaluate --run $id }
uv run hyperhyperllm staged train-hypernetworks
foreach ($id in '15','16','17') { uv run hyperhyperllm evaluate --run $id }
uv run hyperhyperllm staged train-hyperhypernetwork
uv run hyperhyperllm staged evaluate
uv run hyperhyperllm staged generate --model-id 0 --prompt "Once upon a time"
```

`staged evaluate` scores run 18. Keep the original and intermediate checkpoints for [these comparisons](../src/hyperhyperllm/evaluate.py). Model IDs 0, 1 and 2 correspond to originals 02, 06 and 10 through generators 15, 16 and 17 respectively. Read the individual scores in `18/eval.json` under `endpoints` at `E06.0`, `E06.1` and `E06.2`. The aggregate perplexity is the geometric mean across targets, obtained by exponentiating their mean loss. [Preservation](../src/hyperhyperllm/analysis.py) requires paired scores for all three originals. Weight error alone cannot establish that the models still behave alike. For generation alone, the final export suffices.

### Alternative methods

These are individual examples of the remaining conditioning schedules and the unchunked dense projection.

```powershell
uv run hyperhyperllm train --mode static
uv run hyperhyperllm train --mode token
uv run hyperhyperllm train --mode prompt --generator dense --levels 2 --seed 0
uv run hyperhyperllm train --mode prompt --generator dense --levels 1 --seed 0
uv run hyperhyperllm evaluate --generator dense
uv run hyperhyperllm generate --generator dense --levels 2 --prompt "Once upon a time"
```

## Generation from a release

For a published run, download its folder with [hf](https://huggingface.co/docs/huggingface_hub/guides/cli). A folder is available only after training. Each root checkpoint is a safetensors state dictionary, paired with a configuration and byte-level tokenizer. No remote model code is executed.

The [duration comparison](../reports/reviews/10-sensitivity.md) uses `step-1024.safetensors` in [runs 15–18](https://huggingface.co/BurnyCoder/HyperHyperLLM/tree/main/runs). Check each file against the SHA-256 digest in the corresponding `results/<id>/train.json` under `checkpoints["1024"]`. The final export remains `model.safetensors`. The early files contain only model weights. Optimizer and restart state stay private.

```powershell
uv run hf download BurnyCoder/HyperHyperLLM --include "runs/01/*" --local-dir .private/export
uv run hyperhyperllm generate --folder .private/export/runs/01 --prompt "Once upon a time"
```

### Sampling for interactive use

The registered examples choose the most likely token each time. For a different continuation, add the following flags to the generation command. The sample seed controls a separate random stream. It has no effect on initialization, training order or evaluation. Vary it to explore continuations.

```powershell
uv run hyperhyperllm generate --run 01 --prompt "One rainy morning a little frog" --temperature 0.8 --top-k 40 --sample-seed 7
```

With positive temperature the sampler scales the top k eligible logits, normalizes them and [samples one token](https://docs.pytorch.org/docs/stable/generated/torch.multinomial.html). The end-of-story marker remains eligible. Padding and the beginning marker are excluded. The model was trained on 32-token prompts. Shorter or longer prefixes shift this input distribution. Output is limited to 96 more tokens within 128 total. Samples from a selected prompt or random seed are illustrative only.

## Interpretation

Negative log-likelihood (NLL) is the average cost in nats of predicting a true continuation token. Smaller is better. Perplexity is exp(NLL). Accuracy is the fraction of correct top-ranked next tokens. HN means one generator. HHN means two. RMS is the square root of the mean square. The [staged objective](../src/hyperhyperllm/model.py) divides each squared reconstruction error by the corresponding tensor's variance pooled over training identities, with a small stabilizer, then averages over weights and identities. KL divergence measures the expected extra log loss under the original model's predictions. Causal tests keep the decoder input fixed while changing its generated weights. See [the design](../reports/plan.md), [sources](../reports/literature-review.md) and [preregistration](../reports/preregistration.md).

### What the dashboard samples

The [dataset builder](../src/hyperhyperllm/data.py) sets aside 512 development stories and 2,048 test stories. [Training](../src/hyperhyperllm/train.py) and [evaluation](../src/hyperhyperllm/evaluate.py) use smaller fixed development panels for diagnostics.

|Reading|Stories used|
|---|---|
|Development loss and accuracy during language-model training|First 32 development stories|
|Live training continuations|First 2 development stories|
|Evaluation examples, repeated trigrams and exact eight-token matches in training text|First 3 development stories per target identity|
|Prompt differences and one-token weight changes, where applicable|First 2 development stories|
|Dense generation spectrum|First 32 development stories|
|Held-out language scores|2,048 test stories, weighted by valid continuation tokens|

Use the development examples to inspect individual behaviors. The small overlap check cannot estimate memorization across the corpus. Staged training curves measure weight reconstruction error. Language quality is assessed separately.

### Timing and resources

[Latency measurements](../src/hyperhyperllm/evaluate.py) repeat a single full-length development story at batch size one. After 3 warm-ups, 32 timed repetitions measure initial weight construction and then 96 forced next-token predictions. The second interval includes every later weight regeneration in the per-token method. Reported tokens per second use that second interval.

The [monitor](../src/hyperhyperllm/runtime.py) samples GPU activity across the device and CPU activity across the system. The live panel shows recent observations. Run summaries give sampled mean utilization, peak resident memory for the process and its children, and peak PyTorch tensor allocation for VRAM. Other workloads can affect utilization. Short spikes can escape periodic sampling. Board energy, when available, integrates sampled GPU power only. After a restart, elapsed training time carries forward while utilization, memory peaks and energy can cover only the latest process. See the [independent review](../reports/reviews/01-independent.md).

Development examples include excerpts from [TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories/blob/f54c09fd23315a6f9c86f9dc80f725de7d8f9c64/README.md), by Ronen Eldan and Yuanzhi Li, under [CDLA-Sharing 1.0](https://cdla.dev/sharing-1-0/). Public checkpoints are experimental and may repeat or memorize material. Do not treat generated statements as facts.

## Verify the staged initialization audit

The [post hoc audit](../reports/reviews/04-reconstruction.md) compares stored initial code tables and decoder weights. These commands download the public tensors for the three original models, three hypernetworks and the final generator. They check SHA-256 digests and run only array arithmetic.

```powershell
uv run hf download BurnyCoder/HyperHyperLLM --include "runs/02/*" --include "runs/06/*" --include "runs/10/*" --include "runs/15/*" --include "runs/16/*" --include "runs/17/*" --include "runs/18/*" --local-dir .private/export
uv run python scripts/initialization.py --checkpoints .private/export/runs --results results
```

The output replaces the tracked [diagnostic JSON](../results/initialization.json) using the same evidence. The association cannot identify the effect of initialization without a controlled intervention.

The [final seed review](../reports/reviews/11-final.md) checks which direct decoder shares starting draws with the first block in each repeat. After the preceding download, fetch the extra starting weights. This check compares arrays without running a model or writing any results.

```powershell
uv run hf download BurnyCoder/HyperHyperLLM --include "runs/4[6-9]/step-0.safetensors" --include "runs/5[01]/step-0.safetensors" --local-dir .private/export
uv run python scripts/initialization.py --repeats --checkpoints .private/export/runs --results results
```

To reproduce the [independent assignment review](../reports/reviews/05-initialization.md), download the additional controls after the preceding seven models. The audit checks digests, code values, projections and the two independent calculations of the paired intervals.

```powershell
uv run hf download BurnyCoder/HyperHyperLLM --include "runs/7[4-9]/*" --include "runs/8[01]/*" --local-dir .private/export
uv run python scripts/audit_assignment.py --checkpoints .private/export/runs
```

## Maintainer workflow

The [release commands](../src/hyperhyperllm/release.py) `publish` and `queue` are owner-only. They require the repository's `results/` directory, authenticated GitHub and Hugging Face access, and the original study checkpoints. Keep the official release environment separate from the local reproduction settings. Commit and merge source changes before launching. The queue checks the project and branch, processes the registered order, saves a local publication marker for each milestone and retries interrupted work. Create `logs/PAUSE` to stop between stages. Delete that marker only when resuming intentionally. The public outputs are available without any keys. Credentials, full terminal traces and optimizer snapshots stay local.
