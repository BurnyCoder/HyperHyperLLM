# 142 · HyperHyperLLM prompt dense LR 0.002

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/142/train.json) · [Observations](learnings.md)


```json
{
  "id": "142",
  "mode": "prompt",
  "levels": 2,
  "seed": 0,
  "lr": 0.002,
  "profile": "A",
  "generator": "dense",
  "tuning": "dense"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|142|HyperHyperLLM prompt dense LR 0.002|0|evaluated|2.385|10.858|0.460|1.80|24.24|1.04|21.05|2.18|

[Endpoint metrics](../../../results/142/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E21.0|Dense, two generators|—|196,252|2.38492|10.858|45.95%|0.80|
|E23.0|Swapped prompt|—|196,252|2.38654|10.876|45.92%|0.52|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said she was too high. She was so excited to see the little girl.

At the park, Lucy saw a big, a big tree. She wanted to play with it. She asked her mom, &quot;Mom, can I have a piece of a big pile.&quot;

Her mom smiled and said, &quot;Yes, I can help you. I can&#x27;t find it.&quot;

Lucy was so excited. She asked her</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> went to the park to play with his friends. Timmy was very happy and he wanted to play with his friends.

Timmy&#x27;s friend, Timmy, came to play with his friends. He said, &quot;Hi, I ammer!&quot; Timmy was so happy and said, &quot;I&#x27;m sorry for you to play with me?&quot;

Timmy said, &quot;I want to play with me, but I will help you.&quot;

Timmy was sad</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and the bags.

One day, the little girl was playing in the bag of her bag. She was so excited to see the bags and she was so excited. She ran to the bathroom and started to cry.

The baby was so excited! She ran to the bathroom and started to cry. She was so excited! She ran to the bathroom</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
