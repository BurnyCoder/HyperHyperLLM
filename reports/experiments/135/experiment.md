# 135 · HyperLLM static LR 0.008

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/135/train.json) · [Observations](learnings.md)


```json
{
  "id": "135",
  "mode": "static",
  "levels": 1,
  "seed": 0,
  "lr": 0.008,
  "profile": "D",
  "tuning": "static"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|135|HyperLLM static LR 0.008|0|evaluated|2.391|10.924|0.456|0.82|9.88|0.15|20.95|1.92|

[Endpoint metrics](../../../results/135/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E03.0|Static|—|196,252|2.39098|10.924|45.58%|0.86|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;Hi, please, please!&quot;

Lucy was so excited to see the path and said, &quot;I&#x27;m going to the party. I will be amazing.&quot;

The parents said, &quot;I&#x27;m going to the party!&quot;

So, Lucy&#x27;s mom came to the party and said, &quot;I&#x27;m going to the party. I will</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny rock in the park. He wanted to play with it, but he was too high.

Timmy was sad and wanted to play with his friends. He asked his friend, &quot;Can I play with you?&quot; His friend said, &quot;Yes, I can&#x27;t play with it?&quot;

Timmy said, &quot;I don&#x27;t know. I want to play with it?&quot;

Timmy said, &quot;I don&#x27;t know what</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and her family. One day, she was playing in the basket and she saw a big, shiny pink paper. She was so excited that she wanted to help her mom.

The little girl was so excited that she wanted to help her mom. She asked her mom if she could go to the party. Her mom said yes, but she was so excited. She was so excited that she wanted to help her</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
