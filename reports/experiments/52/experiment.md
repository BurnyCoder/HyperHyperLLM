# 52 · HyperHyperLLM static

[Protocol](../../preregistration.md) · [Training record](../../../results/52/train.json) · [Observations](learnings.md)


```json
{
  "id": "52",
  "mode": "static",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|52|HyperHyperLLM static|0|evaluated|3.082|21.793|0.338|0.90|12.43|0.16|21.52|1.95|

[Endpoint metrics](../../../results/52/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E03.0|Static|—|196,252|3.08158|21.793|33.76%|0.77|
|E04.0|Untrained|—|196,252|7.41013|1652.649|0.13%|0.44|
|E08.0|Static noise on Network 2|—|196,252|3.08546|21.878|33.68%|0.62|
|E08.1|Static noise on Network 3|—|196,252|3.08391|21.844|33.64%|0.70|

Also recorded without a loss (latency traces): E20.0.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom told her that she was a big, she saw a big, but she was too high.

One day, she saw a big, and she was a big, but she was too high. She was so excited and she couldn&#x27;t find it. She asked her mom, &quot;What&#x27;s that&#x27;s acccessy, but it was too high. I&#x27;m so happy and said, &quot;I&#x27;m going to do it?&quot;

</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, but he was too high. He was so excited to see what was too high.

Timmy was so excited to see what was too. He was so excited to see what was too. He was so excited and he wanted to play with his friends. He was so excited and he couldn&#x27;t find the paper.

After a big, Timmy saw a big, he saw a big, but he was too high</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> on her. She was so excited to play with her.

One day, the park was a big, and she was a big, and she wanted to go to the park. She was so excited and she couldn&#x27;t find it. She was so excited and she couldn&#x27;t find her.

The little girl was so excited and she couldn&#x27;t find it. She was so excited and she couldn&#x27;t find it. She was so excited and she couldn&#x27;t find her</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
