# 26 · HN ← 10 cosine

[Protocol](../../preregistration.md) · [Training record](../../../results/26/train.json) · [Observations](learnings.md)


```json
{
  "id": "26",
  "mode": "staged",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "10"
  ],
  "loss": "cosine"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|26|HN ← 10 cosine|0|evaluated|2.954|19.179|0.358|0.49|9.56|0.05|40.30|1.86|

[Endpoint metrics](../../../results/26/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|10|196,252|2.95382|19.179|35.75%|2.28|

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m sorry, I&#x27;m going to play with you.&quot;

As she was playing, she saw a big, and said, &quot;I&#x27;m going to play with me?&quot;

The little girl asked, &quot;I&#x27;m going to play with me?&quot;

The little girl asked, &quot;Yes, I&#x27;m going to play with me?&quot;

The little girl asked, &quot;Yes, I&#x27;m going to play with me?&quot;

The</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> was walking inviting a big tree. He was so excited to see what it was.

Timmy was very happy. He was so excited to see the store. He was so excited to see the store. He was so excited! He was so excited!

Timmy was so excited to see the pull of the park. He was so excited! He was so excited! He was so excited!

Timmy was so happy</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>dy and she wanted to play with her friends.

One day, she saw a big, a little girl named Sally drove her. She was so excited to see what she was inside. She was so excited to see the puppy.

The little girl was so excited. She was so excited to see the puppy. She was so excited to see the puppy. She was so excited.

Then</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
