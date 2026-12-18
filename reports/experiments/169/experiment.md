# 169 · HyperHyperLLM prompt dense LR 0.016

[Protocol](../../amendment-tuning-extension.md) · [Training record](../../../results/169/train.json) · [Observations](learnings.md)


```json
{
  "id": "169",
  "mode": "prompt",
  "levels": 2,
  "seed": 0,
  "lr": 0.016,
  "profile": "A",
  "generator": "dense",
  "tuning": "dense",
  "extension": 2
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|169|HyperHyperLLM prompt dense LR 0.016|0|evaluated|2.403|11.054|0.451|1.83|20.46|1.04|11.84|2.18|

[Endpoint metrics](../../../results/169/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E21.0|Dense, two generators|—|196,252|2.40280|11.054|45.15%|0.66|
|E23.0|Swapped prompt|—|196,252|2.50273|12.216|43.16%|0.38|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to her. She was very excited and said, &quot;I&#x27;m going to be careful and I will help you.&quot;

Lucy was so excited. She asked her mom if she could go. Her mom said, &quot;I want to go to the park.&quot;

The little girl was so excited to play with her mom. She said, &quot;I want to go to the park.&quot;

The little girl was so excited to play with her mom. She</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny toy car in the park. He wanted to play with it, but he was too high.

Timmy&#x27;s mom came to help him. He asked his mom if he could go to the park. Timmy said, &quot;I want to play with me?&quot;

Timmy said, &quot;Yes, I can&#x27;t find it.&quot; Timmy was sad and didn&#x27;t know what to do. He tried to catch the ball and held it</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients.

One day, she was walking in the garden when she saw a big, blue blue blue blue. She was so excited! She ran to the kitchen and started to cry.

Then, she saw a big, green path. She was so excited! She ran to the kitchen and started to cry. She was so excited and she ran to the kitchen.</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
