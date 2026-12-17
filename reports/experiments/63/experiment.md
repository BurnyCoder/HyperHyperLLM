# 63 · HyperLLM token

[Protocol](../../preregistration.md) · [Training record](../../../results/63/train.json) · [Observations](learnings.md)


```json
{
  "id": "63",
  "mode": "token",
  "levels": 1,
  "seed": 1,
  "lr": 0.001,
  "profile": "U"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|63|HyperLLM token|1|evaluated|2.927|18.665|0.369|61.33|24.88|0.38|15.42|2.20|

[Endpoint metrics](../../../results/63/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E14.0|Token, one generator|—|196,252|2.92663|18.665|36.86%|32.45|
|E15.0|Untrained token, one generator|—|196,252|7.51073|1827.553|0.07%|32.78|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to be careful. You can&#x27;t be fun, but it was too scared.

Suddenly, she saw a big, she was very happy. She was so excited. She was so excited. She was so excited. She was so excited. She wanted to play with her. She was so excited. She was so excited.

Suddenly, she heard a loud noise. She was so excited. She was so excited.</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, but he was too high. He was so happy to play with his friends. He was so excited to help him and he was very happy.

Timmy was so excited and he was very happy. He was so excited to help him and he was very happy. He was so happy to help him and he was very happy. He was so happy to help him and he was very sad. Timmy was so excited to help him and he was</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients.

One day, the bug was playing in the park. She was so excited and she wanted to play with her mom. She was so excited and she was very happy.

The little girl was so excited. She was so excited. She was so excited and she was very happy. She was so excited. She wanted to help her mom, so she was so excited.

The little girl was so excited. She was so excited</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
