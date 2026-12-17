# 25 · HN ← 06 cosine

[Protocol](../../preregistration.md) · [Training record](../../../results/25/train.json) · [Observations](learnings.md)


```json
{
  "id": "25",
  "mode": "staged",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "06"
  ],
  "loss": "cosine"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|25|HN ← 06 cosine|0|evaluated|2.965|19.392|0.353|0.39|6.69|0.05|21.09|1.86|

[Endpoint metrics](../../../results/25/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|06|196,252|2.96487|19.392|35.32%|2.28|

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to be a big, but it was too high. I&#x27;m going to be careful and said, &quot;I&#x27;m going to be careful. Inside the air.

Then, the little girl was very happy. She asked her mom if she could help. She was so excited to be careful and said, &quot;I&#x27;m going to be careful. I&#x27;m going to belong the making for a wal</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he saw a big, but he was too high. He was very happy and he wanted to play with his friends.

Then, Timmy&#x27;s mom said, &quot;I&#x27;m heavy. It&#x27;s a big, Timmy. It&#x27;s a big, Timmy. He was so happy to the park and he said, &quot;I&#x27;m heres to the cute and see what it was.

Timmy&#x27;s mom said</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>. One day, she saw a big, and she was very happy. She was so excited to see what it was.

Then, she was so excited to see what it was. She was so excited to see what it was. She was and she had to behind her.

Then, she was so excited. She was so excited to see what was. She was and she had to beach it. She was so happy.
</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
