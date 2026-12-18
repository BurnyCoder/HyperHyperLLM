# 33 · HHN ← 15,16,17 width 128

[Protocol](../../preregistration.md) · [Training record](../../../results/33/train.json) · [Observations](learnings.md)


```json
{
  "id": "33",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "15",
    "16",
    "17"
  ],
  "hidden": 128
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|33|HHN ← 15,16,17 width 128|0|evaluated|3.509|33.413|0.267|0.32|9.73|0.08|10.92|1.67|

[Endpoint metrics](../../../results/33/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|3.02836|20.663|34.36%|2.38|
|E06.1|Recreated hierarchy|06|196,252|3.64058|38.114|24.43%|2.05|
|E06.2|Recreated hierarchy|10|196,252|3.85788|47.365|21.16%|2.23|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/33/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mommy saw a big, the little girl named Lily saw a big, but she didn&#x27;t know what to do. 

Lily was very sad and asked her mom if she could not find it. She wanted to play with her mom, but she didn&#x27;t know what to do. She asked her mom if she could not find it. 

Lily was so excited to help her mommy. She asked her mom if she could not find it. She asked her mom if she</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, accola. He wanted to play with his friends.

Timmy was very sad and didn&#x27;t know what to do. He wanted to play with his mom and they were very happy.

But then, Timmy saw a big, but he couldn&#x27;t find it. He wanted to play with his mom and said, &quot;I want to play with you.&quot;

Timmy was so excited. He said, &quot;I&#x27;m</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ivered. One day, she saw a big, she saw a big puppy. She was so excited to the puppear.

The little girl was so excited to the girl. She was so excited to the girl. She was so excited to the girl. She was so excited to the girl.

The girl was so excited to the girl. She was so excited to the girl. She was so excited to the girl.</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
