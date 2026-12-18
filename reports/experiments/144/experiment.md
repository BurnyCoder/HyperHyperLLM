# 144 · HyperHyperLLM prompt dense LR 0.004

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/144/train.json) · [Observations](learnings.md)


```json
{
  "id": "144",
  "mode": "prompt",
  "levels": 2,
  "seed": 0,
  "lr": 0.004,
  "profile": "A",
  "generator": "dense",
  "tuning": "dense"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|144|HyperHyperLLM prompt dense LR 0.004|0|evaluated|2.353|10.521|0.465|1.76|24.17|1.04|21.14|2.18|

[Endpoint metrics](../../../results/144/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E21.0|Dense, two generators|—|196,252|2.35339|10.521|46.45%|0.69|
|E23.0|Swapped prompt|—|196,252|2.37074|10.705|46.16%|0.44|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m sorry, you can&#x27;t find the way to play with me?&quot;

The little girl was so excited and said, &quot;I&#x27;m sorry, you can&#x27;t find the way to play with me?&quot;

The little girl was so excited. She said, &quot;I&#x27;m sorry, you can&#x27;t find it.&quot;

Lucy was so excited. She was so excited. She was so excited. She asked her mom if she could go to</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny rock. He wanted to play with it. He asked his friend, &quot;Can I play with my toy?&quot;

His mom said, &quot;Yes, I can help you.&quot;

Timmy was sad and didn&#x27;t know what to do. He was very happy and started to cry. He tried to catch the rock, but he couldn&#x27;t find it. He tried to catch it, but it was too high.
</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients. One day, she was walking in the park when she saw a big, a little girl. She was so excited! She wanted to see what was inside.

The girl was so excited! She asked her mom if she could go to the park. Her mom said yes, and she was so excited. She was so excited to see the kitchen and she was so excited.

The girl was so excited! She was so</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
