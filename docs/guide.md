# Reproducing HyperHyperLLM

Run from the root of a clone. Use [uv](https://docs.astral.sh/uv/) with Python 3.12 and a CUDA 13.2-compatible NVIDIA driver on Windows or Linux for the registered runs. Small checks can run on CPU. The first sync downloads a large GPU wheel. The default local root on Windows in .env.example is D:\AI\hyperhyperllm. Change HH_HOME to a private absolute folder if needed. The source parquets are cached in its sibling shared/TinyStories. Set TINYSTORIES_DIR to override the parent of the pinned revision folder.

```powershell
uv sync --frozen
Copy-Item .env.example .env
uv run pytest -q
uv run hyperhyperllm prepare
uv run hyperhyperllm dashboard
```

Open [the local dashboard](http://127.0.0.1:8765). In a second terminal:

```powershell
uv run hyperhyperllm train --mode prompt
uv run hyperhyperllm evaluate --run 01
uv run hyperhyperllm generate --prompt "Once upon a time"
uv run hyperhyperllm report
uv run hyperhyperllm status
```

Training automatically resumes from a trusted local restart, including Adam moments, RNGs, schedule position and the stream cursor. Never put an untrusted file into this folder. Pass --micro 8 to reduce concurrent prompts on a small GPU. Story batch size stays fixed. Stop the local server with Ctrl+C. Local live snapshots show the training subset and full development samples. Public Pages serves released measurements only.

## Registered variants

See [the exact order](../reports/runs.md) before running comparisons. Choose any ID with --run. Direct training is 02 and matched initialization is 03. The convenience invocations below illustrate the methods. Reuse completed originals. A staged user only needs the final export to decode.

```powershell
uv run hyperhyperllm train --mode prompt --levels 1
uv run hyperhyperllm staged train-llms
uv run hyperhyperllm staged train-hypernetworks
uv run hyperhyperllm staged train-hyperhypernetwork
uv run hyperhyperllm staged evaluate
uv run hyperhyperllm staged generate --model-id 0 --prompt "Once upon a time"
uv run hyperhyperllm train --mode static
uv run hyperhyperllm train --mode token
uv run hyperhyperllm train --mode prompt --generator dense --levels 2 --seed 0
uv run hyperhyperllm train --mode prompt --generator dense --levels 1 --seed 0
uv run hyperhyperllm evaluate --generator dense
uv run hyperhyperllm generate --generator dense --levels 2 --prompt "Once upon a time"
```

For a published run, download its folder with [hf](https://huggingface.co/docs/huggingface_hub/guides/cli). A folder is available only after training. Each root checkpoint is a safetensors state dictionary, paired with a configuration and byte-level tokenizer. No remote model code is executed.

```powershell
hf download BurnyCoder/HyperHyperLLM --include "runs/01/*" --local-dir .private/export
uv run hyperhyperllm generate --folder .private/export/runs/01 --prompt "Once upon a time"
```

## Interpretation

NLL is the average cost in nats of predicting a true continuation token. Smaller is better. Perplexity is exp(NLL). Accuracy counts exact top-ranked next tokens. HN means one generator. HHN means two. RMS is the square root of the mean square. Normalized MSE measures reconstruction error in units of within-group variance. KL is the mean extra log loss for matching the original model’s distribution. Causal tests keep the decoder input fixed while changing its generated weights. See [the design](../reports/plan.md), [sources](../reports/literature-review.md) and [preregistration](../reports/preregistration.md).

Development examples include excerpts from [TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories/blob/f54c09fd23315a6f9c86f9dc80f725de7d8f9c64/README.md), by Ronen Eldan and Yuanzhi Li, under [CDLA-Sharing 1.0](https://cdla.dev/sharing-1-0/). Public checkpoints are experimental and may repeat or memorize material. Do not treat generated statements as facts.

## Maintainer workflow

Only the owner runs the release commands with authenticated gh and Hugging Face tools. Commit and merge source changes before launching. The queue checks the project and branch, processes the registered order, saves a local publication marker for each milestone and retries interrupted work. Create logs/PAUSE to stop between stages. Delete that marker only when resuming intentionally. The public outputs are available without any keys. No credentials, full terminal traces or optimizer snapshots are part of the release.
