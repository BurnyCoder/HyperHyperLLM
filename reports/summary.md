# Findings

**3/73 trained · 2 models evaluated · 10/187 scheduled evaluations completed.** 70 mandatory training runs remain. The optional scaling slot is counted once selected. Recorded training 2.70 min and evaluation 0.96 min. Remaining training forecast 437–2365 min (7.28–39.42 h) from the original estimates, excluding reviews, uploads and debugging. Local compute, no rented GPU.

Sampled GPU board energy was 0.0015 kWh across 5 measured stages out of 5. This includes other GPU activity and excludes the rest of the computer. Power before a process restart may be missing.

|Comparison|Seeds|Δ NLL|95% paired story interval|Verdict|
|---|---|---:|---|---|
|Prompt vs direct|[0]|0.14867|[0.14432, 0.15298]|preliminary|

Negative differences favor the first model. Intervals describe variation across stories conditional on the trained checkpoints. Single-seed results are preliminary. Accuracy is a fraction. GPU and CPU are sampled means. Memory is the measured peak, with VRAM from the PyTorch allocator.

### 01 · HyperHyperLLM prompt

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom told her to play with her mom. She was so excited and she didn&#x27;t know what to do.

Suddenly, she heard a big, but she was too big and she was a big, but she was too big and she was a big and she had to go. She was so excited and she couldn&#x27;t find it.

After a big, she saw a big, she saw a big, but she was too big, but she was</pre>

### 02 · Direct Transformer

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her →  mom said, &quot;I&#x27;m going to play with you. I want to play with her mom and play with her. It was a big, but it was too.

Suddenly, Lily&#x27;s mom came to the park. She was so excited to see the pet and she was very happy. She was so excited to see the patch and she was very happy. She was so happy to the patch and she was very happy.

A</pre>
