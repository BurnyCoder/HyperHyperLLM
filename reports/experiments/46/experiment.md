# 46 · HN ← 02

[Protocol](../../preregistration.md) · [Training record](../../../results/46/train.json) · [Observations](learnings.md)


```json
{
  "id": "46",
  "mode": "staged",
  "levels": 1,
  "seed": 10,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "02"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|46|HN ← 02|10|evaluated|2.968|19.452|0.355|0.29|4.10|0.05|17.49|1.67|

[Endpoint metrics](../../../results/46/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|02|196,252|2.96797|19.452|35.47%|2.11|

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to go to the park!&quot;

Her mom said, &quot;I&#x27;m sorry, I&#x27;m going to play with your toys.&quot;

The little girl was so excited to go to the park. She was so excited to go to the park. She was so excited to see the pless and said, &quot;I&#x27;m sorry, I&#x27;m sorry for you. I want to go to the park.&quot;

The little girl was</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, but he was playing with his friends. He was so excited to play with his friends, but he was too.

Timmy&#x27;s mom said, &quot;I&#x27;m sorry, I can&#x27;t to play with you, but you have to play with your toys.&quot; Timmy was so excited and said, &quot;I&#x27;m sorry, but I have to play with your toys.&quot;

Timmy was so excited and said, &quot;I&#x27;m sorry, but I can</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients. One day, she saw a big, she saw a big party. She was so excited to go to the park and she was very happy.

The little girl was so excited to go to the park. She was so excited to go to the park and she was very happy. She was so excited to see the pless and she was very happy.

The little girl was so excited to go to the pless the</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
