# 37 · HHN ← 34,35,36

[Protocol](../../preregistration.md) · [Training record](../../../results/37/train.json) · [Observations](learnings.md)


```json
{
  "id": "37",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "34",
    "35",
    "36"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|37|HHN ← 34,35,36|0|evaluated|5.937|378.738|0.046|0.29|5.60|0.05|19.40|1.67|

[Endpoint metrics](../../../results/37/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|5.93881|379.483|3.91%|2.78|
|E06.1|Recreated hierarchy|06|196,252|5.58979|267.680|5.88%|2.62|
|E06.2|Recreated hierarchy|10|196,252|6.28193|534.821|3.93%|2.67|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/37/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> homeed to homeen will benenenenenenenenenenenenenenenenenenenenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizeniz</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre>ed.Onked.bied.bied to homeenenenenenenenenenenenenenenenenenenenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizeniz</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>.bed to homeenenenenenenenenenenenenenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizenizen</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
