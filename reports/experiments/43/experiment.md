# 43 · HHN ← 15,17

[Protocol](../../preregistration.md) · [Training record](../../../results/43/train.json) · [Observations](learnings.md)


```json
{
  "id": "43",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "15",
    "17"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|43|HHN ← 15,17|0|evaluated|3.116|22.553|0.327|0.30|9.40|0.06|18.25|1.67|

[Endpoint metrics](../../../results/43/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|2.94369|18.986|35.87%|2.59|
|E06.1|Recreated hierarchy|10|196,252|3.28805|26.791|29.59%|2.22|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 6 recorded, from target index 0 (targets 0, 1 are in [eval.json](../../../results/43/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to play with you!&quot;

Her mom said, &quot;I&#x27;m going to play with you.&quot;

The little girl was so happy and asked, &quot;I&#x27;m going to play with you.&quot;

The little girl was so happy and said, &quot;I&#x27;m going to play with you?&quot;

The little girl was so happy and said, &quot;I&#x27;m sorry, I can you.&quot;

The little girl was so happy</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, a little girl named Lily. Lily was very happy and didn&#x27;t know what to do.

Lily was playing with her mom and dad. She wanted to play with her mom and dad.

Lily was very happy. She wanted to play with her toys and the pless. She asked her mom if he could go to the park. Timmy was so happy and said, &quot;I&#x27;m going to play with you, but you have to play</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> her to her. One day, she saw a big, she saw a big paper. She was so excited to see what was.

The little girl was very happy. She was so excited to the perforta. She was so excited to the perfect the perf.

The little girl was so excited. She was so excited and she was very happy. She was so happy to the perfort. She</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
