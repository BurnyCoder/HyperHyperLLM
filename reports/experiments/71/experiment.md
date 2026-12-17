# 71 · HyperLLM prompt dense

[Protocol](../../preregistration.md) · [Training record](../../../results/71/train.json) · [Observations](learnings.md)


```json
{
  "id": "71",
  "mode": "prompt",
  "levels": 1,
  "seed": 1,
  "lr": 0.001,
  "profile": "B",
  "generator": "dense"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|71|HyperLLM prompt dense|1|evaluated|2.426|11.311|0.453|1.60|12.92|0.41|8.03|2.20|

[Endpoint metrics](../../../results/71/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E22.0|Dense, one generator|—|196,252|2.42576|11.311|45.25%|0.59|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;Mommy, can I have a big party.&quot;

Lucy was very excited and asked, &quot;What is that?&quot; Her mom said, &quot;Yes, I can help you. I want to play with you.&quot;

Lucy was so happy and said, &quot;Yes, I can&#x27;t play with you.&quot;

Lucy was so happy and said, &quot;Yes, I can&#x27;t play with you.&quot; Lucy was so happy and said</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, red ball. He wanted to play with the ball, but he was too high.

Timmy&#x27;s friend, Timmy, came to his friend, Timmy. He was sad and didn&#x27;t want to play with his friends. Timmy was sad and didn&#x27;t want to play with his friends. Timmy was sad and didn&#x27;t want to play with his friends.

Timmy&#x27;s friend, Timmy. He asked his friends if he could play with his</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and her mom had a big smile. She would go to the park and play with her friends.

One day, the little girl was playing with her friends. She was so excited to play with her friends. She ran to the park and saw a big, red ball. She wanted to play with the ball, but she couldn&#x27;t find it.

The little girl was so excited to play with her friends. She ran to the ball and saw</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
