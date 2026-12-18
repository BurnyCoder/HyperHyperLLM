# 16 · HN ← 06

[Protocol](../../preregistration.md) · [Training record](../../../results/16/train.json) · [Observations](learnings.md)


```json
{
  "id": "16",
  "mode": "staged",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "06"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|16|HN ← 06|0|evaluated|2.969|19.467|0.353|0.40|10.62|0.05|22.95|1.67|

[Endpoint metrics](../../../results/16/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|06|196,252|2.96872|19.467|35.27%|2.66|
|E07.0|Untrained generator|06|196,252|7.41012|1652.617|0.13%|2.11|

Also recorded without a loss (latency traces): E20.0.

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;Weee, I can&#x27;t be a big, but she was so excited.

So she was so excited to the park, she saw a big, who was a big, so she decided to take a big, so she decided to take a big, so she saw a big, a big, a big, a big tree. She was so excited to see what it was.

Then, she was so excited to the</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he saw a big, but he was too high. He was very happy and he was very sad.

Timmy was very happy and he was very happy. He wanted to play with his mom. He was so excited to the park, but he was too high. He was so excited to his mom and he was very happy.

Timmy was so excited to the park, he saw a big, he saw a big tree</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ient. One day, she was playing in the park, she was a big, so she decided to take a big, so she decided to take a big, so she went to the park.

The little girl was so excited to the park, she was a big, so she decided to take a big, so she went to the park. She was so excited to see what it was.

The little girl was so excited to her mom and said</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
