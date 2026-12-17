# Findings

**Prompt conditioning** — Across 1 matched training seed, the loss with two generators was 0.0372 nats per token higher compared with one generator. The paired difference was +0.0372 (95% story interval +0.0336 to +0.0408). The result is preliminary. Lower loss means the model assigned more probability to the observed continuation on average. This does not measure story coherence.

**14/81 trained · 14 models evaluated · 44/199 scheduled evaluations completed.** 67 mandatory training runs remain. The optional scaling slot is counted once selected. Recorded training 7.80 min and evaluation 5.94 min. Remaining training forecast 433–2353 min (7.22–39.22 h) from the original estimates, excluding reviews, uploads and debugging. Local compute, no rented GPU.

Sampled GPU board energy was 0.0052 kWh across 28 measured stages out of 28. This includes other GPU activity and excludes the rest of the computer. Power before a process restart may be missing.

|Comparison|Seeds|Δ NLL|95% paired story interval|Verdict|
|---|---|---:|---|---|
|Prompt|[0]|0.03718|[0.03359, 0.04084]|preliminary|
|Prompt vs direct|[0]|0.14867|[0.14432, 0.15298]|preliminary|
|Prompt vs matched|[0]|0.17616|[0.17185, 0.18039]|preliminary|

Functional preservation across known checkpoints — contradicted. See the [paired estimates](../results/analysis.json).

Negative differences favor the first model. Intervals describe variation across stories conditional on the trained checkpoints. Single-seed results are preliminary. Accuracy is a fraction. GPU and CPU are sampled means. Memory is the measured peak, with VRAM from the PyTorch allocator.

## Code assignment crossover · descriptive post hoc analysis

Cells show held-out negative log likelihood (NLL) in nats per target token. For each target, subtract the mean of the other two rows from the bold cell. Negative differences favor the designated assignment. The overall difference weights the three targets equally. Paired 95% story bootstrap intervals are unadjusted and conditional on these fitted models.

### Inner generator

The code seed matches the direct model seed on the diagonal. Initial projection weights stay fixed across rows.

Pending complete paired evidence.

### Outer generator

Roll +i gives target i the original first block of codes. All three inner generators shared an initialization, so this is a block assignment contrast without a unique seed match. Target order stays fixed.

Pending complete paired evidence.

**Reconstruction caveat** — A post hoc [initialization audit](../results/initialization.json) found shared starting draws between source A and the first code tables at both levels. A’s advantage cannot be attributed to model identity alone. See the [reconstruction review](reviews/04-reconstruction.md).

### 01 · HyperHyperLLM prompt

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom told her to play with her mom. She was so excited and she didn&#x27;t know what to do.

Suddenly, she heard a big, but she was too big and she was a big, but she was too big and she was a big and she had to go. She was so excited and she couldn&#x27;t find it.

After a big, she saw a big, she saw a big, but she was too big, but she was</pre>

### 02 · Direct Transformer

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said, &quot;I&#x27;m going to play with you. I want to play with her mom and play with her. It was a big, but it was too.

Suddenly, Lily&#x27;s mom came to the park. She was so excited to see the pet and she was very happy. She was so excited to see the patch and she was very happy. She was so happy to the patch and she was very happy.

A</pre>

### 03 · Direct · matched

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said &quot;Hello, I can&#x27;t worry, but it was too high. I&#x27;m so happy.

Suddenly, Lucy&#x27;s mom came to the park. She was so excited and she was very happy. She was so excited and she wanted to play with her. She was so excited and she wanted to play with her.

She said, &quot;I&#x27;m going to be careful. It&#x27;s a big, but it was too h</pre>

### 04 · HyperLLM prompt

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said, &quot;Hello, I can&#x27;t find your room.&quot;

Her mom smiled and said, &quot;I want to play with your toys.&quot;

Her mom smiled and said, &quot;I want to play with the perf. I want to play with the pet.&quot;

Max said, &quot;I want to play with the pet.&quot;

Then, the pull of the pull and said, &quot;I want</pre>

### 15 · HN ← 02

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said, &quot;I&#x27;m going to play with you. I want to play with her mom and play with her. It was a big, but it was too.

Suddenly, Lily&#x27;s mom came to the park. She was so excited to see the pet and she was very happy. She was so excited to see the patch and she was very happy. She was so excited to see the patch and she was very happy.

</pre>

### 18 · HHN ← 15,16,17

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said, &quot;I can I have to belong, you can&#x27;t being.&quot;

John was very excited. He was so excited. He was so excited. He was so excited. He was so excited to belong. He was so excited. He was so excited. He was so excited.

John was so excited. He was so excited. He was so excited. He was so excited. He was so excited.</pre>
