# Findings

**Prompt conditioning** — Across 3 matched training seeds, the loss with two generators was 0.0455 nats per token higher compared with one generator. The paired difference was +0.0455 (95% story interval +0.0435 to +0.0475). The result contradicts lower NLL with two generators. Lower loss means the model assigned more probability to the observed continuation on average. This does not measure story coherence.

**82/82 trained · 82 models evaluated · 199/199 scheduled evaluations completed.** 0 mandatory training runs remain. The optional scaling slot is counted once selected. Recorded training 593.03 min and evaluation 38.25 min. Remaining training forecast 0–0 min (0.00–0.00 h) from the original estimates, excluding reviews, uploads and debugging. Local compute, no rented GPU.

Sampled GPU board energy was 0.4699 kWh across 164 measured stages out of 164. This includes other GPU activity and excludes the rest of the computer. Power before a process restart may be missing.

|Comparison|Seeds|Δ NLL|95% paired story interval|Verdict|
|---|---|---:|---|---|
|Prompt|[0, 1, 2]|0.04551|[0.04350, 0.04753]|contradicts lower NLL|
|Static|[0, 1, 2]|0.06703|[0.06504, 0.06907]|contradicts lower NLL|
|Token|[0, 1, 2]|0.04050|[0.03826, 0.04280]|contradicts lower NLL|
|Dense|[0, 1, 2]|0.01863|[0.01622, 0.02096]|contradicts lower NLL|
|Prompt vs direct|[0, 1, 2]|0.14186|[0.13925, 0.14452]|contradicts lower NLL|
|Prompt vs matched|[0, 1, 2]|0.17521|[0.17245, 0.17796]|contradicts lower NLL|
|Mean across schedules|[0, 1, 2]|0.05101|[0.04941, 0.05261]|contradicts lower NLL|

Functional preservation across known checkpoints — contradicted. See the [paired estimates](../results/analysis.json).

Negative differences favor the first model. Intervals describe variation across stories conditional on the trained checkpoints. Single-seed results are preliminary. Accuracy is a fraction. GPU and CPU are sampled means. Memory is the measured peak, with VRAM from the PyTorch allocator.

## Code assignment crossover · descriptive post hoc analysis

Cells show held-out negative log likelihood (NLL) in nats per target token. For each target, subtract the mean of the other two rows from the bold cell. Negative differences favor the designated assignment. The overall difference weights the three targets equally. Paired 95% story bootstrap intervals are unadjusted and conditional on these fitted models.

### Inner generator

The code seed matches the direct model seed on the diagonal. Initial projection weights stay fixed across rows.

Mean difference [95% interval] **-0.048312 [-0.048957, -0.047654]**.

|Assignment|Target 02|Target 06|Target 10|
|---|---:|---:|---:|
|Seed 0|**[2.925932](../results/15/E05.0.npz)**|[2.968722](../results/16/E05.0.npz)|[2.959568](../results/17/E05.0.npz)|
|Seed 1|[2.976731](../results/74/E05.0.npz)|**[2.917801](../results/75/E05.0.npz)**|[2.961569](../results/76/E05.0.npz)|
|Seed 2|[2.968039](../results/77/E05.0.npz)|[2.965345](../results/78/E05.0.npz)|**[2.911319](../results/79/E05.0.npz)**|
|Difference [95% interval]|-0.046453 [-0.047488, -0.045405]|-0.049233 [-0.050277, -0.048167]|-0.049249 [-0.050400, -0.048086]|

### Outer generator

Roll +i gives target i the original first block of codes. All three inner generators shared an initialization, so this is a block assignment contrast without a unique seed match. Target order stays fixed.

Mean difference [95% interval] **-0.074022 [-0.078560, -0.069475]**.

|Assignment|Target 15|Target 16|Target 17|
|---|---:|---:|---:|
|Roll +0|**[3.057347](../results/18/E06.0.npz)**|[4.592089](../results/18/E06.1.npz)|[3.895240](../results/18/E06.2.npz)|
|Roll +1|[3.127393](../results/80/E06.0.npz)|**[4.236461](../results/80/E06.1.npz)**|[5.064761](../results/80/E06.2.npz)|
|Roll +2|[3.190241](../results/81/E06.0.npz)|[4.728779](../results/81/E06.1.npz)|**[4.783377](../results/81/E06.2.npz)**|
|Difference [95% interval]|-0.101470 [-0.104672, -0.098297]|-0.423973 [-0.432202, -0.415629]|+0.303376 [+0.291940, +0.314776]|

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

### 52 · HyperHyperLLM static

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom told her that she was a big, she saw a big, but she was too high.

One day, she saw a big, and she was a big, but she was too high. She was so excited and she couldn&#x27;t find it. She asked her mom, &quot;What&#x27;s that&#x27;s acccessy, but it was too high. I&#x27;m so happy and said, &quot;I&#x27;m going to do it?&quot;

</pre>

### 60 · HyperHyperLLM token

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom told her to her mom and said, &quot;I&#x27;m going to play with your toys.&quot;

The little girl was so excited to the mouse. She was so excited to see what it was. She was so excited to go to the mouse and she was so excited. She was so excited to go to the mouse and she was so excited.

The little girl was so excited to the mouse. She was so excited to help her. She</pre>

### 68 · HyperHyperLLM prompt dense

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said, &quot;Mommy, I want to play with it.&quot;

Lucy was so excited to see the party. She was so excited to see the party. She was so excited to see the party.

When she got to the party, she saw a big party. She was so excited! She asked her mom, &quot;Mommy, what is that?&quot;

Her mom said, &quot;Yes</pre>

### 69 · HyperLLM prompt dense

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom came to her room and said, &quot;Don&#x27;t worry, I&#x27;m going to be a piece of the room. It&#x27;s so much funny.

Lucy was very excited. She wanted to play with her mom and dad. She said, &quot;I&#x27;m sorry, I&#x27;m going to be a piece of the piece of the piece of the piece of the piece of the piece.</pre>
