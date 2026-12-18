# 53 · HyperLLM static

[Protocol](../../preregistration.md) · [Training record](../../../results/53/train.json) · [Observations](learnings.md)


```json
{
  "id": "53",
  "mode": "static",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "D"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|53|HyperLLM static|0|evaluated|3.024|20.566|0.345|0.87|13.74|0.15|23.16|1.95|

[Endpoint metrics](../../../results/53/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E03.0|Static|—|196,252|3.02365|20.566|34.48%|0.72|
|E04.0|Untrained|—|196,252|7.41013|1652.635|0.13%|0.42|

Also recorded without a loss (latency traces): E20.0.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;What&#x27;s myster!&quot;

Her mom smiled and said, &quot;What&#x27;s a big, I&#x27;m going to help you. I have to go to the store to go to the park. She was so excited to go to the store and the store.

Then, she saw a big, and said, &quot;I&#x27;m going to the store!&quot;

Thenglep, the creather</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, and he was a big, and he wanted to play with his friends.

Timmy was very happy and saw a big bit. He was very happy and he was very happy. He was so excited to play with his friends. He was so excited and he was very happy.

As they were very happy and saw a big bit. He was very happy and he was very happy. He was so excited and he was very</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>. One day, she saw a big, a big dog named Lily&#x27;s met. She wanted to play with her mom and she was so happy.

As they were so excited to play with her. She was so excited to make a big puppe. She was so excited and she was a big bit in the bitcess.

Suddenly, a big dog named Lily&#x27;s mom and said, &quot;I&#x27;m going to the</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
