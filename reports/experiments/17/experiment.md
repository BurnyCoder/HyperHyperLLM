# 17 · HN ← 10

[Protocol](../../preregistration.md) · [Training record](../../../results/17/train.json) · [Observations](learnings.md)


```json
{
  "id": "17",
  "mode": "staged",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "10"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|17|HN ← 10|0|evaluated|2.960|19.290|0.356|0.36|11.00|0.05|26.02|1.67|

[Endpoint metrics](../../../results/17/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|10|196,252|2.95957|19.290|35.57%|2.69|
|E07.0|Untrained generator|10|196,252|7.41012|1652.617|0.13%|1.91|

Also recorded without a loss (latency traces): E20.0.

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to her mom and said, &quot;I&#x27;m going to play with me?&quot;

The little girl was so excited and said, &quot;I&#x27;m going to go to the paint. I&#x27;m going to the puppy.&quot;

As she was playing, she saw a big, and said, &quot;I&#x27;m going to the paint. I&#x27;m going to the please.&quot;

The little girl was so excited and said,</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, and he was walking in the park. He was very excited and he was very happy.

Timmy was very excited. He was very sad. He was very excited. He was very excited. He was very excited.

Timmy was very sad. He was very sad. He was so excited! He was so excited! He was so excited!

Timmy was very sad. He was so excited, he saw a big tree</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>dy and he was very happy.

One day, she saw a big, a big, and saw a big, and said, &quot;I&#x27;m going to be a big, but it was too high. It was a big, and it was very happy.

The little girl was very excited. She was so excited! She was so excited!

The little girl was so excited. She was so excited that she was very happy. She was so</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
