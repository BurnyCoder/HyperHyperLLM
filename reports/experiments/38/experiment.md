# 38 · HHN ← 15,16,17 chunk 64

[Protocol](../../preregistration.md) · [Training record](../../../results/38/train.json) · [Observations](learnings.md)


```json
{
  "id": "38",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "15",
    "16",
    "17"
  ],
  "chunk": 64
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|38|HHN ← 15,16,17 chunk 64|0|evaluated|8.531|5068.290|0.001|0.28|7.30|0.05|18.56|1.67|

[Endpoint metrics](../../../results/38/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|7.32213|1513.420|0.11%|2.47|
|E06.1|Recreated hierarchy|06|196,252|9.02162|8280.220|0.02%|2.25|
|E06.2|Recreated hierarchy|10|196,252|9.24852|10389.222|0.05%|2.48|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/38/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> happrefepl if feeling?verfepl if feeling?verfepl if feeling?verfeverfeverfeverfeverfeverfeverfeverfeverfeverfeververververververververververververververververververververververververververververververververververververververververververververververververververververververververver</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre>pl if feelingenedpl if feeling?verk?verk?verfeverververververververververververververververververververververververververververververververververververververververververververververververververververververververververververververververververververververververververververververververver</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> findHplplplplplplplplplplplplplplplplplplplplplplplplplplplplplplplplplpl if feelingenedplplpl if feelingenedplplplplplplplplplpl if feelingenedplplplplplplplplplplplplplplplplplplplplplplplplplplplplplplplplpl if feelingenedpl if</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
