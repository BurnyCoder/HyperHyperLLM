# 45 · HHN ← 15,16,17 early

[Protocol](../../preregistration.md) · [Training record](../../../results/45/train.json) · [Observations](learnings.md)


```json
{
  "id": "45",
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
  "source_step": 1024
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|45|HHN ← 15,16,17 early|0|evaluated|3.501|33.145|0.262|0.30|7.80|0.07|11.85|1.67|

[Endpoint metrics](../../../results/45/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|3.03297|20.759|34.17%|2.45|
|E06.1|Recreated hierarchy|06|196,252|3.87847|48.350|20.39%|1.86|
|E06.2|Recreated hierarchy|10|196,252|3.59127|36.280|24.13%|1.98|
|early:E05.0|Recreated decoder at update 1,024|02|196,252|2.93444|18.811|36.21%|1.61|
|early:E05.1|Recreated decoder at update 1,024|06|196,252|3.26163|26.092|29.92%|1.70|
|early:E05.2|Recreated decoder at update 1,024|10|196,252|3.23572|25.425|30.07%|1.64|
|early:E06.0|Recreated hierarchy at update 1,024|02|196,252|3.44434|31.323|26.59%|5.47|
|early:E06.1|Recreated hierarchy at update 1,024|06|196,252|6.79122|890.000|2.21%|1.98|
|early:E06.2|Recreated hierarchy at update 1,024|10|196,252|5.81207|334.312|4.78%|2.06|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/45/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom saw a big, she saw a big pet. She was so excited to see what was.

Suddenly, she saw a big puppy. She was very happy. She was so excited to see what was. She was so excited to see what was.

Then, she saw a big puppy. She was so excited to see what was. She was so excited to see what it was. She was so excited.</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big pet a big, and saw a big pet. He was very happy.

Timmy was very excited. He was very happy. He was so excited to see what was. He was so excited to see what was. He was so excited to see what was.

Then, he saw a big pupping in the sky. He was so excited to see what was. He was so excited to see what was. He</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>iver search. One day, she saw a big puppy. She was so excited to see what was.

The little girl was so excited to do. She was so excited to see what was. She was so excited.

The little girl was so excited to see what was. She was so excited. She was so excited to see what it was.

The little girl was very happy. She was so excited to see what</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
