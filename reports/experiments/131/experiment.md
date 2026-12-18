# 131 · HyperLLM static LR 0.002

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/131/train.json) · [Observations](learnings.md)


```json
{
  "id": "131",
  "mode": "static",
  "levels": 1,
  "seed": 0,
  "lr": 0.002,
  "profile": "D",
  "tuning": "static"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|131|HyperLLM static LR 0.002|0|evaluated|2.721|15.191|0.399|0.96|8.93|0.15|34.93|1.92|

[Endpoint metrics](../../../results/131/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E03.0|Static|—|196,252|2.72071|15.191|39.93%|0.83|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;Mommy, can I have a bit in the park. I can&#x27;t find it?&quot;

She asked. &quot;I&#x27;m going to the park to play with the party. I can&#x27;t find it.&quot;

Mum smiled and said, &quot;I&#x27;m going to the park!&quot;

Her mom said, &quot;I&#x27;m a big, I am ambrella. I want to play with it?&quot;</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, and he saw a big dog. He wanted to play with it. He was so happy and he wanted to play with it.

Timmy was so excited. He wanted to play with his friends. He wanted to play with his friends. He was so happy and he ran to the park.

Timmy was so happy. He wanted to play with his friends. He wanted to play with his friends.

Timmy was so happy</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients. One day, she was playing in the bag. She was so excited and she went to the park.

The little girl was so excited to see what was inside. She was so excited and she couldn&#x27;t find anything. She was so excited and she couldn&#x27;t find anything.

The little girl was so excited. She was so excited and she started to cry. She was so excited. She was so excited and she was so</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
