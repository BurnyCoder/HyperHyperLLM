# 139 · HyperLLM prompt dense LR 0.00025

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/139/train.json) · [Observations](learnings.md)


```json
{
  "id": "139",
  "mode": "prompt",
  "levels": 1,
  "seed": 0,
  "lr": 0.00025,
  "profile": "B",
  "generator": "dense",
  "tuning": "dense"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|139|HyperLLM prompt dense LR 0.00025|0|evaluated|2.828|16.907|0.378|1.72|12.19|0.41|29.73|2.17|

[Endpoint metrics](../../../results/139/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E22.0|Dense, one generator|—|196,252|2.82770|16.907|37.81%|0.88|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to her. She was so excited and she wanted to play with her.

&quot;Hello, I&#x27;m a big, look at the park.

&quot;I&#x27;m going to the park!&quot; said Lily.

&quot;I&#x27;m going to the park.

&quot;I&#x27;m going to the park!&quot; said Lily.

&quot;I&#x27;m sorry, Lily.

&quot;I&#x27;m ame time!&quot; said Lily.

&quot;I</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, red car. He was very happy and wanted to play with his friends.

Timmy was very happy and wanted to play with his friends. He asked his mom, &quot;I&#x27;m sorry, Timmy. I want to play with it?&quot;

&quot;No, I can&#x27;t find it. &quot;I want to play with your toys. I want to play with your toys.&quot;

Timmy was sad. He wanted to play with his mom.</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and sets. One day, she saw a big, a big, a big, across a big tree. It was a big, puppy and it was very happy.

The little girl was so excited to help her. She was so excited and she wanted to play with her. She asked her mom if she could go to the park. She said, &quot;I want to play with you.&quot;

The little</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
