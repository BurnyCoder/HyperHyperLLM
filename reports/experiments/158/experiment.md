# 158 · HyperLLM prompt dense LR 0.008

[Protocol](../../amendment-tuning-extension.md) · [Training record](../../../results/158/train.json) · [Observations](learnings.md)


```json
{
  "id": "158",
  "mode": "prompt",
  "levels": 1,
  "seed": 0,
  "lr": 0.008,
  "profile": "B",
  "generator": "dense",
  "tuning": "dense",
  "extension": 1
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|158|HyperLLM prompt dense LR 0.008|0|evaluated|2.328|10.262|0.467|1.73|15.52|0.41|34.60|2.17|

[Endpoint metrics](../../../results/158/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E22.0|Dense, one generator|—|196,252|2.32846|10.262|46.73%|0.62|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to her and said, &quot;I&#x27;m sorry, Lucy. I&#x27;m going to be a bit scared. I will help you.

Lucy was so excited to see what she was doing. She asked her mom if she could go to the park. Her mom said yes and they both said, &quot;I&#x27;m sorry, Lucy. I will help you. I will help you. I will help you.&quot;

Lucy was so excited to</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> found a big, shiny rock. He was very happy and wanted to play with it.

Timmy&#x27;s friend, Timmy, came to play. He said, &quot;Hi, I want to play with you, but you need to be careful.&quot; Timmy was sad and didn&#x27;t know what to do. He asked, &quot;Can I play with me?&quot;

Timmy replied, &quot;I want to play with you.&quot;

Timmy was sad</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients. One day, she was walking through the bowl of the bowl of the bowl. She was so excited and she decided to take a bowl.

The bowl of the bowl and the bowl started to feel better. She was so excited and started to feel the bowl. She ran around and around the bowl of the bowl.

The bowl</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
