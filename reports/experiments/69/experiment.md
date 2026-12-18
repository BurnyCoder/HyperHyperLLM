# 69 · HyperLLM prompt dense

[Protocol](../../preregistration.md) · [Training record](../../../results/69/train.json) · [Observations](learnings.md)


```json
{
  "id": "69",
  "mode": "prompt",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "B",
  "generator": "dense"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|69|HyperLLM prompt dense|0|evaluated|2.439|11.467|0.450|1.66|10.06|0.41|10.91|2.20|

[Endpoint metrics](../../../results/69/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E22.0|Dense, one generator|—|196,252|2.43947|11.467|44.97%|0.55|

Also recorded without a loss (latency traces): E24.0.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to her room and said, &quot;Don&#x27;t worry, I&#x27;m going to be a piece of the room. It&#x27;s so much funny.

Lucy was very excited. She wanted to play with her mom and dad. She said, &quot;I&#x27;m sorry, I&#x27;m going to be a piece of the piece of the piece of the piece of the piece of the piece.</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, red ball. He wanted to play with it, but he was too high.

Timmy&#x27;s friend, a big dog named Billy. He was very happy. He wanted to play with his ball, but he didn&#x27;t know what to do. He asked his friend, &quot;Can I play with you?&quot; His friend said, &quot;I want to play with it?&quot;

Timmy said, &quot;I want to play with it?&quot;</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ibles and her parents. One day, she was playing in the kitchen and she was very excited. She wanted to go to the kitchen, but she was too hot.

Then, she was so excited to see the kitchen. She was so excited and she ran to the kitchen. She was so excited that she could not find it. She was so excited!

The</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
