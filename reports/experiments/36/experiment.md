# 36 · HN ← 10 chunk 64

[Protocol](../../preregistration.md) · [Training record](../../../results/36/train.json) · [Observations](learnings.md)


```json
{
  "id": "36",
  "mode": "staged",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "10"
  ],
  "chunk": 64
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|36|HN ← 10 chunk 64|0|evaluated|5.401|221.735|0.068|0.31|7.18|0.04|24.61|1.67|

[Endpoint metrics](../../../results/36/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|10|196,252|5.40148|221.735|6.82%|2.19|

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> so like to mout so to del b.pping to a b.. was so like to mout a b.bn was so like to mouted.pping to a b..bn was so to a b... and and and and and and mar to a b.... and and and and and and and mar to a b..... and and and and and and and and mar</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw that mum.ze, so to a bi saw that mobn would mouted.pping to a bi started to a b... and to a b.. and and to a b... and and and to a b... and and and and and to a b..... and and and and and to a b...............</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>.bn flew to a bi saw a b...bn was hat.. and and and and and to a b... and and and and and mar to a b.... and and and and and and to a b..... and and and and and and and mar to a b...... and and and and and and and...........</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
