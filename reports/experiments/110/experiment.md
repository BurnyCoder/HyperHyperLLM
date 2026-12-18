# 110 · HyperHyperLLM prompt LR 0.008

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/110/train.json) · [Observations](learnings.md)


```json
{
  "id": "110",
  "mode": "prompt",
  "levels": 2,
  "seed": 1,
  "lr": 0.008,
  "profile": "P",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|110|HyperHyperLLM prompt LR 0.008|1|evaluated|2.473|11.861|0.440|0.88|35.71|0.53|22.71|2.15|

[Endpoint metrics](../../../results/110/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.47327|11.861|43.96%|0.75|
|E11.0|Swapped prompt|—|196,252|2.48340|11.982|43.84%|0.45|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to her and said, &quot;I&#x27;m going to be careful. You can help you help me?&quot;

Lucy was so excited to see what was inside. She asked her mom if she could go to the park. Her mom said, &quot;I&#x27;m going to be careful. I&#x27;m going to be careful. You can help you help me?&quot;

Lucy said, &quot;Yes, I can&#x27;t get it.&quot;

Her mom smiled and said</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, apple in the park. He wanted to play with the ball. He asked his friend, a little boy named Timmy, but he was too high.

Timmy was sad and wanted to play with his friends. He asked his friend, a little boy named Timmy. Timmy was so excited to see the ball. He said, &quot;I want to play with me?&quot;

Timmy said, &quot;I want to play with me?&quot;</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and painted the puppy. One day, she saw a big, shiny bathroom. She was so excited to see the puppy. She was so excited to see the puppy.

The little girl was so excited to see the puppy. She was so excited to see the puppy. She was so excited to see the puppy. She was so</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
