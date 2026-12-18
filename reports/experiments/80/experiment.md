# 80 · HHN ← 15,16,17 code roll +1

[Protocol](../../amendment-initialization.md) · [Training record](../../../results/80/train.json) · [Observations](learnings.md)


```json
{
  "id": "80",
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
  "code_roll": 1
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|80|HHN ← 15,16,17 code roll +1|0|evaluated|4.143|62.983|0.208|0.43|12.36|0.07|18.57|1.67|

[Endpoint metrics](../../../results/80/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|3.12739|22.814|32.08%|3.30|
|E06.1|Recreated hierarchy|06|196,252|4.23646|69.163|17.75%|2.72|
|E06.2|Recreated hierarchy|10|196,252|5.06476|158.343|12.64%|2.59|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/80/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to her to her. One day, Lily was a big, she saw a big box in the ground. She said, &quot;I want to play with myst!&quot;. &quot;I am a big, Lily?&quot;

Her mommy replied, &quot;I want to play with myst!&quot;, Lily replied, &quot;I want to play with my toy?&quot; I&#x27;m sad. &quot;I&#x27;m going to play with myst!&quot; I have a</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big box in the ground. He was a big and he was a biggerous. He was so excited to play with his friends.

Tim was so excited to the park to the park to the park. He was so excited to the breet. He was so excited to the breet. He was so excited to the breet.

The little girl was amazed. She said, &quot;I want to go to</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>iver she had a big box. One day, she was a big, she was a big, and she was a big, and she was a big, and she was a big, and she was a big, and she was a big, and she was a big, and she was a big and she was a little mouse. The little girl was so excited to her. The little girl was so she asked the little girl to her. The little girl was</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
