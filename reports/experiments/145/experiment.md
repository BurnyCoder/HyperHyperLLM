# 145 · HyperLLM prompt dense LR 0.004

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/145/train.json) · [Observations](learnings.md)


```json
{
  "id": "145",
  "mode": "prompt",
  "levels": 1,
  "seed": 0,
  "lr": 0.004,
  "profile": "B",
  "generator": "dense",
  "tuning": "dense"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|145|HyperLLM prompt dense LR 0.004|0|evaluated|2.338|10.358|0.467|1.58|13.38|0.41|23.80|2.17|

[Endpoint metrics](../../../results/145/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E22.0|Dense, one generator|—|196,252|2.33774|10.358|46.65%|0.64|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to her and said, &quot;I&#x27;m sorry, Lucy. Let&#x27;s go to the park.&quot;

Lucy was so excited to see the little girl. She asked her mom, &quot;What is that?&quot;

Lucy said, &quot;I&#x27;m sorry, but you have to be careful. You can&#x27;t get the best today.&quot;

Lucy was so excited. She asked her mom, &quot;Can I have a cake?&quot;
</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny rock in the sky. He wanted to play with it, but he was too high.

Timmy&#x27;s friend, Timmy, came over to play. He saw the rock and wanted to play with it. He asked his friend, &quot;Can I play with you?&quot;

Timmy said, &quot;Yes, I can&#x27;t play with you.&quot; Timmy was sad and didn&#x27;t know what to do. He was very happy and he wanted</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and her family. One day, she went to the kitchen and saw a big, green cake. She was so excited and she wanted to go to the kitchen.

The family was so excited. She asked her mom if she could go to the kitchen. The kitchen was so excited. She asked her mom if she could go to the kitchen.

The family was</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
