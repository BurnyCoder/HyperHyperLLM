# 81 · HHN ← 15,16,17 code roll +2

[Protocol](../../amendment-initialization.md) · [Training record](../../../results/81/train.json) · [Observations](learnings.md)


```json
{
  "id": "81",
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
  "code_roll": 2
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|81|HHN ← 15,16,17 code roll +2|0|evaluated|4.234|69.002|0.190|0.44|12.53|0.07|24.21|1.67|

[Endpoint metrics](../../../results/81/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|3.19024|24.294|31.22%|3.17|
|E06.1|Recreated hierarchy|06|196,252|4.72878|113.157|13.08%|2.81|
|E06.2|Recreated hierarchy|10|196,252|4.78338|119.507|12.61%|2.51|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/81/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m a big, it&#x27;s appycle and I want to play appopposty. It was a baking for a while, and the voice.

Suddenly, the voice and saw a big tree. It was apping and the cool. It was amazed and it was amazed. She was so excited to the pench and the p</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he saw a big, and he was a bushing. He was a big and he was affff to his room. He was apping and he was afff touch it.

&quot;Hi, here is mysty?&quot; Timmy said, &quot;I&#x27;m a big, but he is not to play with his room?&quot; Timmy said, &quot;I&#x27;m a big, but he is not to play</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> her appycle. She was apping and she was a bushed the cook.

One day, the park, the little girl was amazed her mom and her mom came to her to her. She was so excited to her mom and said, &quot;I&#x27;m amazed?&quot;

Suddenly, the girl named Lily&#x27;s mom said, &quot;I&#x27;m amazed, it&#x27;s applepa</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
