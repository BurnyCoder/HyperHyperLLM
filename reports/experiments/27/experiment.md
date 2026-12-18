# 27 · HHN ← 24,25,26

[Protocol](../../preregistration.md) · [Training record](../../../results/27/train.json) · [Observations](learnings.md)


```json
{
  "id": "27",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "24",
    "25",
    "26"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|27|HHN ← 24,25,26|0|evaluated|3.845|46.774|0.228|0.34|9.50|0.07|19.95|1.67|

[Endpoint metrics](../../../results/27/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|3.02449|20.583|34.36%|2.55|
|E06.1|Recreated hierarchy|06|196,252|4.52668|92.451|14.81%|2.16|
|E06.2|Recreated hierarchy|10|196,252|3.98479|53.774|19.15%|2.27|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/27/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mommy was very happy and she was a big, so she was too. She was so excited to go to the park and she was very happy.

One day, Lily saw a big, a little girl named Lily. She was so excited to go to the park and she was too. She was so excited to the park and she was very happy. She was so excited to the patch and she was too. She was so excited to the patch</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, a big, and saw a big dog. He was very excited and he was very happy.

Timmy was very sad. He was very sad and didn&#x27;t know what to do. He was so excited to see the paper and he was very happy. He was so excited to see the perfect and he was very happy. He was so excited to see the paper and he was very happy. He was so excited</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> her mails. She was so excited and she was a big, but she was too.

One day, she was playing with her favorite and she was a big, so she was a big, and she was a big, so she was too. She was so excited and she was very happy. She was so excited and she was so excited.

The little girl was so excited to the patch and she was ac</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
