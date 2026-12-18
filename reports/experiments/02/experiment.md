# 02 · Direct Transformer

[Protocol](../../preregistration.md) · [Training record](../../../results/02/train.json) · [Observations](learnings.md)


```json
{
  "id": "02",
  "mode": "direct",
  "levels": 0,
  "seed": 0,
  "lr": 0.001,
  "profile": "D"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|02|Direct Transformer|0|evaluated|2.926|18.646|0.363|0.81|10.23|0.15|20.14|1.78|

[Endpoint metrics](../../../results/02/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E01.0|Add-one bigram|—|196,252|3.43437|31.012|22.80%|0.45|
|E02.0|Direct|—|196,252|2.92563|18.646|36.32%|0.42|
|E04.0|Untrained|—|196,252|7.48676|1784.270|0.09%|0.34|

Also recorded without a loss (latency traces): E20.0.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to play with you. I want to play with her mom and play with her. It was a big, but it was too.

Suddenly, Lily&#x27;s mom came to the park. She was so excited to see the pet and she was very happy. She was so excited to see the patch and she was very happy. She was so happy to the patch and she was very happy.

A</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he saw a big, and saw a big tree. He was very happy.

Timmy was very sad. He was very happy. He was so excited to play with his friends. He was so excited to play with his friends.

Timmy was very sad. He was so excited to play with his friends. He was so excited to play with his friends. He was so happy. He was so happy. He was so happy.</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>iver of her. One day, she saw a big, she saw a big path. She was so excited to the park and she was very happy.

The little girl was so excited to the little girl. She was so excited to the little girl and she was very happy. She was so excited to the little girl and she was very happy. She was so excited to the little girl and she was very happy.

The little girl was so</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
