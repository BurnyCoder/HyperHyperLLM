# 49 · HHN ← 46,47,48

[Protocol](../../preregistration.md) · [Training record](../../../results/49/train.json) · [Observations](learnings.md)


```json
{
  "id": "49",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "46",
    "47",
    "48"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|49|HHN ← 46,47,48|0|evaluated|3.891|48.970|0.212|0.43|10.86|0.07|22.14|1.67|

[Endpoint metrics](../../../results/49/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|3.96335|52.633|21.26%|3.38|
|E06.1|Recreated hierarchy|06|196,252|3.86807|47.850|20.95%|2.78|
|E06.2|Recreated hierarchy|10|196,252|3.84223|46.629|21.33%|2.70|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/49/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom saidld.

Sara got outside to play with her mom&#x27;s mom&#x27;s mom&#x27;s mom&#x27;s voice. Lily was excited she asked Lily, &quot;Wh a big, I&#x27;re time to find a little girl. It&#x27;s mom said Lilâ€™mma&#x27;s nothing going to findttttens.&quot;

Sara was playing outside to play with the park. She was playing outside to play with her mom&#x27;s not</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> was playing outside to play with a big, but he was nothing.

Same bear asked Tommy, &quot;It&#x27;s a big, but you can I have you can&#x27;t find anym?&quot; Tim said sorry.

Timmy&#x27;s mom said sorry. He was sad &quot;It&#x27;s a big, but you can&#x27;t find a big tree. It&#x27;s noticed a big tree look. It&#x27;s noticed a big tree. It was noting. Tim</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ard.

One day, her mom said to do. She was playing outside her mom.

Her little girl was playing outside her mom. It was playing outside. It was playing outside. It was playing outside.

Her little girl was playing outside her mom. She was playing outside.

Her little girl. She was playing outside her mom&#x27;s noticed a big tree. She was playing outside.

Her little girl.</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
