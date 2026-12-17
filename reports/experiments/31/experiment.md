# 31 · HN ← 10 width 128

[Protocol](../../preregistration.md) · [Training record](../../../results/31/train.json) · [Observations](learnings.md)


```json
{
  "id": "31",
  "mode": "staged",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "10"
  ],
  "hidden": 128
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|31|HN ← 10 width 128|0|evaluated|2.925|18.639|0.364|0.25|5.56|0.05|12.67|1.67|

[Endpoint metrics](../../../results/31/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|10|196,252|2.92524|18.639|36.37%|2.00|

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to play with you.&quot; 

Lily was so excited and said, &quot;I&#x27;m going to be careful, I&#x27;m going to the paint. I&#x27;m going to the paint of the paints and the bugglse. 

As they were playing with the paint of the paints. She was so excited to see what it was. 

Then, she saw</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, and he was very happy. He wanted to play with his friends.

Timmy was very happy and he was very happy. He was very happy and he was very happy. He was very happy and he was very happy.

Timmy was very happy. He was very happy and he was very happy. He was very happy.

He asked his mom, &quot;We careful, I found a big tree.&quot;

Just</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ient and a big, and a little girl. She was so excited to see what she was.

One day, she saw a big, a little girl named Sally, and said, &quot;Hello, I&#x27;m going to the please.&quot;

The little girl was so excited and said, &quot;I&#x27;m going to be careful. I&#x27;m going to the please.&quot;

The little girl was so excited and said, &quot;I</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
