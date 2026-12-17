# 35 · HN ← 06 chunk 64

[Protocol](../../preregistration.md) · [Training record](../../../results/35/train.json) · [Observations](learnings.md)


```json
{
  "id": "35",
  "mode": "staged",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "06"
  ],
  "chunk": 64
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|35|HN ← 06 chunk 64|0|evaluated|5.152|172.727|0.073|0.29|4.00|0.04|17.95|1.67|

[Endpoint metrics](../../../results/35/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|06|196,252|5.15171|172.727|7.25%|2.47|

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> ap. Lily had to prese to prese to prese to prese to prese to prese to preseas and saidsss and saidsss and saidsss and saidsss and saidsss and saidsss and saidsss and saidsss and saidsss and saidsss and saidss</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> a ping, the mot and mot the apri a pres and mot the mot and the ap. Lily and said sher. Lily and said sher. Lily and said sher. Lily had to ping, the mot and said sher. Lily had to pres and said sher. Lily had to ping and said sher. Lily had to pres and said sher. Lily had to</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>s and the apeds and the ap. Lily and said sher. Lily and said sher. Lily and said sher. Lily and said sher. Lily and said sher. Lily and said sher. Lily and said sher. Lily and said sher. Lily and said sher. Lily and said sher. Mom and said sher. Mom and said sher. Mom and said sher. Mom and said sher.</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
