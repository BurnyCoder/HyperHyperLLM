# 141 · HyperLLM prompt dense LR 0.0005

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/141/train.json) · [Observations](learnings.md)


```json
{
  "id": "141",
  "mode": "prompt",
  "levels": 1,
  "seed": 0,
  "lr": 0.0005,
  "profile": "B",
  "generator": "dense",
  "tuning": "dense"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|141|HyperLLM prompt dense LR 0.0005|0|evaluated|2.571|13.079|0.426|1.56|14.47|0.41|18.77|2.17|

[Endpoint metrics](../../../results/141/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E22.0|Dense, one generator|—|196,252|2.57103|13.079|42.63%|0.72|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;Mommy, can I have a big bit. I can&#x27;t go to the park. I can&#x27;t find it. Inside, it&#x27;s not afraid of the park.

Suddenly, Lucy saw a big, a big, red ball. It was a big, soft and a big, a big, apple. It was a big, soft and accidentally crabled</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, red ball. He wanted to play with it, but he was too big and wanted to play with it.

Timmy was very happy and said, &quot;I&#x27;m sorry, Timmy. I want to play with you?&quot;

Timmy said, &quot;Yes, I can&#x27;t worry, Timmy. I want to play with you.&quot;

Timmy was sad and wanted to play with the ball. He said, &quot;I want to play</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and the kids. One day, she decided to go to the park with her friends.

Then, the kids, the kids, and the kids. She was so excited to go to the park. She was so excited to see what it was.

Then, she saw a big, a little girl named Lily. She was so excited and wanted to play with her. She asked her mom,</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
