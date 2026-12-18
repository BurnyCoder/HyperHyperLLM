# 138 · HyperHyperLLM prompt dense LR 0.00025

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/138/train.json) · [Observations](learnings.md)


```json
{
  "id": "138",
  "mode": "prompt",
  "levels": 2,
  "seed": 0,
  "lr": 0.00025,
  "profile": "A",
  "generator": "dense",
  "tuning": "dense"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|138|HyperHyperLLM prompt dense LR 0.00025|0|evaluated|2.886|17.915|0.369|1.96|25.15|1.04|30.08|2.18|

[Endpoint metrics](../../../results/138/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E21.0|Dense, two generators|—|196,252|2.88562|17.915|36.86%|0.84|
|E23.0|Swapped prompt|—|196,252|2.88583|17.918|36.86%|0.66|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I ammmorn. I have to go to the park!&quot;

The little girl was so excited. She was so excited and she was very happy. She was so excited and she wanted to play with her. She said, &quot;I want to play with you. I want to play with you.&quot;

The little girl was so excited. She said, &quot;I want to play with you. I want to play with it.&quot;</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big tree with his friends. He was very happy and he wanted to play with his mom.

Timmy was very happy and held. He wanted to play with his mom. He was very happy and held it. He was very happy and held it. He was very happy and held it.

Timmy was very excited. He wanted to play with his mom. He was very happy. He wanted to play with his friends.</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> her painted her across. She was so excited to go to the park.

One day, she saw a big, a big bag and a big, a big paint. She was so excited and started to cry. She was so excited and wanted to play with her. She said, &quot;I want to play with you. I want to play with you.&quot;

The little girl was so excited. She said, &quot;</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
