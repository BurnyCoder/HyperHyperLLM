# 18 · HHN ← 15,16,17

[Protocol](../../preregistration.md) · [Training record](../../../results/18/train.json) · [Observations](learnings.md)


```json
{
  "id": "18",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "15",
    "16",
    "17"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|18|HHN ← 15,16,17|0|evaluated|3.848|46.910|0.231|0.45|11.87|0.07|25.05|1.67|

[Endpoint metrics](../../../results/18/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|3.05735|21.271|33.67%|3.26|
|E06.1|Recreated hierarchy|06|196,252|4.59209|98.700|15.02%|2.72|
|E06.2|Recreated hierarchy|10|196,252|3.89524|49.168|20.50%|2.61|
|E07.0|Untrained generator|02|196,252|7.25282|1412.086|0.06%|2.52|
|E07.1|Untrained generator|06|196,252|7.25315|1412.550|0.03%|3.00|
|E07.2|Untrained generator|10|196,252|7.35774|1568.295|0.26%|2.72|

Also recorded without a loss (latency traces): E20.0, E20.1, E20.2.

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/18/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I can I have to belong, you can&#x27;t being.&quot;

John was very excited. He was so excited. He was so excited. He was so excited. He was so excited to belong. He was so excited. He was so excited. He was so excited.

John was so excited. He was so excited. He was so excited. He was so excited. He was so excited.</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he saw a big, butterfly. He was very happy.

Tim was very sad. He was so excited to help the patch, but he was nothing. He was so excited to help the patch, but he was too. He was so excited to help the patch, but he was too. He was so happy.

John was so excited. He was so excited to help the</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> her to her. One day, the little girl was playing with her. There were so excited.

The little girl was so excited. There were so excited.

The little girl was so excited. The girl was so excited. The girl was so excited.

The little girl was so excited. The girl was so excited. The girl was so excited.

The little girl was so excited. There were so excited.

The</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
