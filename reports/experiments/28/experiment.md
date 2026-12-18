# 28 · HHN ← 15,16,17 cosine

[Protocol](../../preregistration.md) · [Training record](../../../results/28/train.json) · [Observations](learnings.md)


```json
{
  "id": "28",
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
  "loss": "cosine"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|28|HHN ← 15,16,17 cosine|0|evaluated|3.821|45.634|0.232|0.44|9.14|0.07|24.44|1.86|

[Endpoint metrics](../../../results/28/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|3.04705|21.053|33.83%|2.75|
|E06.1|Recreated hierarchy|06|196,252|4.52020|91.854|14.67%|2.49|
|E06.2|Recreated hierarchy|10|196,252|3.89470|49.141|21.12%|2.51|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/28/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I can I have to be a path. I can&#x27;t be ready to be amat. Iner, it&#x27;s mom said, &quot;I can I have to be a path. I can&#x27;t be ready to the store.&quot;

Then, the little girl was so excited. &quot;I can I have to be ammer?&quot;. &quot;I can I have to be amazed.</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, a big, and saw a big, and saw a big, butterfly. Timmy was so excited to play with his friends. Timmy was so excited to play with his friends.

Timmy was so excited to play with his friends. He was so excited to play with his friends. He was so excited to play with his friends. He was so excited to play with his friends. Timmy was so excited to play with his friends. Timmy</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ich. One day, a little girl was so excited to be a walk. The girl was so excited to be a walk and she saw a big patch.

The little girl was so excited to the girl. She was so excited to be amazed. She was so excited to be amazed.

The girl was so excited to be amazed. She was so excited to be amazed.</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
