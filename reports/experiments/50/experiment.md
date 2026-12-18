# 50 · HHN ← 15,16,17

[Protocol](../../preregistration.md) · [Training record](../../../results/50/train.json) · [Observations](learnings.md)


```json
{
  "id": "50",
  "mode": "staged",
  "levels": 2,
  "seed": 1,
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
|50|HHN ← 15,16,17|1|evaluated|4.033|56.411|0.208|0.43|12.14|0.07|25.71|1.67|

[Endpoint metrics](../../../results/50/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|3.14435|23.205|31.92%|2.44|
|E06.1|Recreated hierarchy|06|196,252|4.60601|100.084|14.79%|2.33|
|E06.2|Recreated hierarchy|10|196,252|4.34764|77.296|15.72%|2.23|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/50/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I can you so you can you.&quot;

The little girl and said, &quot;I want to play with measure, you can&#x27;t to get a bit with your mom. In&#x27;t to get a bit with her. They were very happy. They were very happy. They had to be careful. They were very happy.

Then, a little girl and said, &quot;I want to play with you.&quot; There,</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> was playing with his friends. He was very happy.

Timmy&#x27;s friend, accidentally, and saw a big, and the bird. He wanted to play with his friends. They had to do it. They had a big, buttons. They had a big, button was too.

Then, a little girl and the bregons. She was so happy. They had to see a p</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> to be. One day, she was a bowm. She was so excited to be a breet to the breet.

The little girl was so excited to belong. She was so happy to the little girl and saw a big, so she was a little girl. She was so happy to the little girl and said, &quot;Hello, little girl, little girl. I want to play with me?&quot;

The little girl</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
