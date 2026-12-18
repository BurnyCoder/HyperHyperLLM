# 153 · HyperLLM prompt LR 0.032

[Protocol](../../amendment-tuning-extension.md) · [Training record](../../../results/153/train.json) · [Observations](learnings.md)


```json
{
  "id": "153",
  "mode": "prompt",
  "levels": 1,
  "seed": 2,
  "lr": 0.032,
  "profile": "H",
  "tuning": "primary",
  "extension": 1
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|153|HyperLLM prompt LR 0.032|2|evaluated|2.471|11.833|0.440|0.98|24.20|0.36|28.62|2.15|

[Endpoint metrics](../../../results/153/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.47087|11.833|44.03%|0.72|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said she had to go to the park. She was so excited to see the candle and she was very happy.

She was so excited to see what she was doing. She was so excited to see the piece of the park. She was so excited to see the bird.

She was so excited to see the bird. She was so excited to see the bird. She was so excited to see the bird.

</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> went to the park to play with his friends. He saw a big dog and wanted to play with it.

Timmy&#x27;s mom said, &quot;Hi, I can&#x27;t find it.&quot; Timmy was sad and didn&#x27;t want to play with the dog. He was so happy and he was very happy. He asked his mom if he could help him.

Timmy was sad because he was very happy. He wanted to play with it. He was so happy</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and make her favorite colors.

One day, she was walking in the garden, she saw a big, shiny box. She wanted to play with her mom and dad. She was so excited to see the box and she was so happy.

The little girl was so excited to see the box. She was so excited to see the box and she was so happy. She was so excited to see the box and she was</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
