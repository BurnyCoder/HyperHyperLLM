# 32 · HHN ← 29,30,31

[Protocol](../../preregistration.md) · [Training record](../../../results/32/train.json) · [Observations](learnings.md)


```json
{
  "id": "32",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "29",
    "30",
    "31"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|32|HHN ← 29,30,31|0|evaluated|4.099|60.278|0.209|0.32|5.73|0.07|11.24|1.67|

[Endpoint metrics](../../../results/32/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|2.99526|19.991|34.84%|2.42|
|E06.1|Recreated hierarchy|06|196,252|4.33664|76.450|16.47%|2.09|
|E06.2|Recreated hierarchy|10|196,252|4.96499|143.308|11.32%|2.36|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/32/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to the park, she was a little breet. She was so excited to help.

One day, Lily&#x27;s mom said, &quot;I want to play with you, it&#x27;s a big, it&#x27;s accross!&quot;

Her mom said, &quot;I&#x27;m sorry, Lily. I can&#x27;t to the park.&quot;

Lily was so excited. She was so excited. She was so excited. She was so excited. She</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, a big, a big, and saw a big, and a big, and saw a big, but it was too. Timmy was very happy.

Timmy was very happy. He was very happy. He was so excited to play with his friend, accoon. He was so excited to play with his friends.

Timmy was very happy. He was so excited to play with his friend, a big, and said</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ivers. One day, she was playing with her mom. She was so excited to go to the park.

Her mom said, &quot;I want to go to the park!&quot;

Her mom said, &quot;I want to go to the park!&quot;

Then, she saw a big, and said, &quot;I want to play with you, it&#x27;s a big, it&#x27;s across!&quot;

Then, she was</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
