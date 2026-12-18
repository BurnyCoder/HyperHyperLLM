# 157 · HyperHyperLLM prompt dense LR 0.008

[Protocol](../../amendment-tuning-extension.md) · [Training record](../../../results/157/train.json) · [Observations](learnings.md)


```json
{
  "id": "157",
  "mode": "prompt",
  "levels": 2,
  "seed": 0,
  "lr": 0.008,
  "profile": "A",
  "generator": "dense",
  "tuning": "dense",
  "extension": 1
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|157|HyperHyperLLM prompt dense LR 0.008|0|evaluated|2.345|10.429|0.465|1.77|26.09|1.04|20.44|2.18|

[Endpoint metrics](../../../results/157/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E21.0|Dense, two generators|—|196,252|2.34462|10.429|46.51%|0.69|
|E23.0|Swapped prompt|—|196,252|2.36730|10.669|46.02%|0.42|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said she had to be careful.

Lucy was very sad and didn&#x27;t know what to do. She asked her mom if she could go to the park. Her mom said yes, but she was too high. She said, &quot;I can&#x27;t go to the park, but be careful. I will help you.&quot;

Lucy was sad and didn&#x27;t want to play with her. She asked her mom if she could go to the park.</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny rock. He wanted to play with it, but he was too small.

Timmy&#x27;s friend, a little boy named Timmy. Timmy was sad and didn&#x27;t know what to do. He asked his friend, &quot;What&#x27;s wrong?&quot; Timmy asked. &quot;I want to play with the rocket, but Timmy said no. Timmy was sad and didn&#x27;t know what to do.

Timmy was sad and didn&#x27;t know what</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and she loved to explore.

One day, she decided to go to the park. She was so excited to see the park and she was so excited. She ran around the park and saw a big, blue cake. She was so excited!

The little girl was so excited! She ran to the park and started to cry. She was so excited. She ran around and saw a big, a big, blue, and the</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
