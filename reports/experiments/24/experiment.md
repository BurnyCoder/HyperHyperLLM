# 24 · HN ← 02 cosine

[Protocol](../../preregistration.md) · [Training record](../../../results/24/train.json) · [Observations](learnings.md)


```json
{
  "id": "24",
  "mode": "staged",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "02"
  ],
  "loss": "cosine"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|24|HN ← 02 cosine|0|evaluated|2.926|18.652|0.363|0.53|12.59|0.05|33.26|1.86|

[Endpoint metrics](../../../results/24/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|02|196,252|2.92597|18.652|36.31%|2.92|

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to play with you, Lily. I want to play with her mom. In&#x27;t to play with her mom.

Lily&#x27;s mom said, &quot;I&#x27;m going to go to the park.&quot;

Lily was so excited to go to the park. She was so excited to see the pless and said, &quot;I want to play with you. You can you like it?&quot;

Her mom said, &quot;I</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he saw a big, and saw a big tree. He was very happy.

Timmy was very sad. He was very sad and didn&#x27;t know what to do. He was very happy. He was so excited to see the pless. He was so excited to see the pull of the crots.

Then, Timmy&#x27;s mom came to the please. He was so excited to see the ple</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>iver of her. One day, she saw a big, she saw a big path. She was so excited to the park and she was very happy.

The little girl was so excited to the little girl and she was very happy. She was so excited to the little girl and she was very happy. She was so excited to the little girl and she was very happy.

The little girl was so excited to the girl. She was so excited</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
