# 79 · HN ← 10 code seed 2

[Protocol](../../amendment-initialization.md) · [Training record](../../../results/79/train.json) · [Observations](learnings.md)


```json
{
  "id": "79",
  "mode": "staged",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "10"
  ],
  "code_seed": 2
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|79|HN ← 10 code seed 2|0|evaluated|2.911|18.381|0.366|0.35|10.58|0.05|18.28|1.67|

[Endpoint metrics](../../../results/79/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|10|196,252|2.91132|18.381|36.62%|2.84|

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to the park, she was very excited.

Suddenly, she saw a big, a little girl named Lily. She was so excited to see what she was. She was so excited to see what she was. She was so excited to see what she was.

Lily was so excited to see what she was. She wanted to play with her mom. She was so excited. She was so excited to see what she was. She was so excited</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, and he was very happy. He was very excited and he wanted to play with his friends.

Timmy was very excited and he wanted to play with his friends. He was so excited to see what he was. He was so excited to see what he was. He was so excited to see what he was.

Timmy was very happy and he was very happy. He was so excited to see what he was. He was so excited</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and a big, and accidentally differents.

One day, the little girl was very excited. She wanted to play with her. She was so excited to see what she was. She was so excited to see what she was.

The little girl was so excited to see what she was. She was so excited to see what she was. She was so excited! She was so excited!

</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
