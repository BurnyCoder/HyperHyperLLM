# 10 · Direct Transformer

[Protocol](../../preregistration.md) · [Training record](../../../results/10/train.json) · [Observations](learnings.md)


```json
{
  "id": "10",
  "mode": "direct",
  "levels": 0,
  "seed": 2,
  "lr": 0.001,
  "profile": "D"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|10|Direct Transformer|2|evaluated|2.908|18.311|0.367|0.78|12.16|0.15|23.90|1.78|

[Endpoint metrics](../../../results/10/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E01.0|Add-one bigram|—|196,252|3.43437|31.012|22.80%|0.45|
|E02.0|Direct|—|196,252|2.90750|18.311|36.70%|0.41|
|E04.0|Untrained|—|196,252|7.26840|1434.249|0.17%|0.33|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to play with me?&quot;

Her mom said, &quot;Yes, I can&#x27;t be a big, butterfly. I&#x27;m going to the paint. I&#x27;m going to the paint.

Suddenly, the little girl was very excited. She wanted to play with her mom. She was so excited to see what she was. She was so excited to see what she was.

She</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, and he was very happy. He wanted to play with his friends.

Timmy was very happy and he was very happy. He was very happy. He was very happy and he was very happy. He was so excited to see what he was.

Timmy was very happy. He was very happy and he was very happy. He was so excited to see what he was.

Timmy was very happy. He was very happy</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and a big, and a little girl named Lily. She was so excited to see what she was.

One day, she saw a big, a little girl named Lily. She was so excited to see what she was. She was so excited to see what she was. She was so excited to see what she was.

Lily was so excited to see her mom. She was so happy and she was so excited. She was so excited to</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
