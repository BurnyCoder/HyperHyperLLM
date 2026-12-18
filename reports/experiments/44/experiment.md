# 44 · HHN ← 16,17

[Protocol](../../preregistration.md) · [Training record](../../../results/44/train.json) · [Observations](learnings.md)


```json
{
  "id": "44",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "16",
    "17"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|44|HHN ← 16,17|0|evaluated|4.437|84.528|0.151|0.29|9.80|0.06|16.79|1.67|

[Endpoint metrics](../../../results/44/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|06|196,252|4.56172|95.748|13.88%|2.69|
|E06.1|Recreated hierarchy|10|196,252|4.31243|74.622|16.39%|2.25|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 6 recorded, from target index 0 (targets 0, 1 are in [eval.json](../../../results/44/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mumme Lily. Sandy were very excited. Lily wanted to wee it. Lily wanted to wee it. Lily wanted to wee it. Lily wanted to week to wearrice. Lily wanted to week to weire. Lily wanted to weire. Lily wanted to weire. Lily wanted to weire. Lily went to her mumbleme. Lily said she could play with him.</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre>e itnts.





 Ieoteed a pretty drice. Indma were very happy. Iekes. Iekes. Indma were very happy. They were very excited. They were very excited. They were very excited. They were very excited. They were very excited. They were very excited. They were very excited. They were very excited. They were very excited. Lily wanted to wee</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> it. playing in the other play with a pretty dr. Sandy was very excited. The old crd. The old crd of her mummy mummy were very excited. The old crd. The old crd. The old crd. The old crice crdinner. The old crice crdinner. The old crice crrdinnes.</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
