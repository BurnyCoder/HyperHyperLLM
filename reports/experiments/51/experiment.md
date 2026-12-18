# 51 · HHN ← 15,16,17

[Protocol](../../preregistration.md) · [Training record](../../../results/51/train.json) · [Observations](learnings.md)


```json
{
  "id": "51",
  "mode": "staged",
  "levels": 2,
  "seed": 2,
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
|51|HHN ← 15,16,17|2|evaluated|4.093|59.943|0.206|0.36|7.08|0.07|17.29|1.67|

[Endpoint metrics](../../../results/51/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|3.18819|24.244|31.13%|2.62|
|E06.1|Recreated hierarchy|06|196,252|4.95293|141.589|13.22%|2.33|
|E06.2|Recreated hierarchy|10|196,252|4.13906|62.744|17.38%|2.27|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/51/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;Let&#x27;s go to the park!&quot; 

Her mom said, &quot;I need to play with you want to play with you want to play with you want to play with you. In&#x27;t like it. 

At the day, she saw a big, but she couldn&#x27;t find it. She said, &quot;I want to play with you want to play with you like you want to play with you. I want to play with you.</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, and saw a big, and saw a big, and saw a big, but it was too small. He wanted to play with his friends.

Timmy&#x27;s mom said, &quot;Why!&quot; His mom said, &quot;Why!&quot; His mom said, &quot;I need to play with you want to play with you want to play with you want to play with you. In&#x27;t like it. In&#x27;t like it. In</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>iver. She was so excited to school and she had to sing on the ground. 

One day, she saw a big, and saw a big, so she could. She saw a big, and started to school. She wanted to play with her friends. 

The little girl was so excited to school and she could play with her mom. She wanted to play with her mom. 

The little girl was so excited</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
