# 42 · HHN ← 15,16

[Protocol](../../preregistration.md) · [Training record](../../../results/42/train.json) · [Observations](learnings.md)


```json
{
  "id": "42",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "15",
    "16"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|42|HHN ← 15,16|0|evaluated|3.199|24.506|0.318|0.29|10.00|0.06|21.94|1.67|

[Endpoint metrics](../../../results/42/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|2.96019|19.302|35.65%|2.70|
|E06.1|Recreated hierarchy|06|196,252|3.43765|31.114|27.98%|2.38|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 6 recorded, from target index 0 (targets 0, 1 are in [eval.json](../../../results/42/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to go to the park!&quot;

Her mom said, &quot;I&#x27;m sorry, I can you so much.&quot;

Her mom said, &quot;I&#x27;m going to go to the park.&quot;

The little girl was so excited to the park, she saw a big, but she was too high. She said, &quot;I want to go to the park!&quot;

Her mom said, &quot;I&#x27;m sorry,</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he saw a big, and saw a big tree. He was very happy.

Timmy&#x27;s mom said, &quot;I want to play with you?&quot; His mom said, &quot;I&#x27;m going to play with the ball!&quot; His mom said, &quot;I&#x27;m sorry, but you can&#x27;t find it.&quot;

Timmy said, &quot;I want to play with the ball!&quot; His mom said, &quot;I want to play with the balloon.</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients. One day, she saw a big, she saw a big, and she saw a big bow. She was so excited to help her.

The little girl was very happy. She was so excited to help her. She was so excited to help her. She was so excited to help her.

The little girl was so excited to help her. She was so excited to help her. She was so excited to help her. She was</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
