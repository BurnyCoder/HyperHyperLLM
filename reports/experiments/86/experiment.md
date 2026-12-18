# 86 · HyperHyperLLM prompt LR 0.002

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/86/train.json) · [Observations](learnings.md)


```json
{
  "id": "86",
  "mode": "prompt",
  "levels": 2,
  "seed": 1,
  "lr": 0.002,
  "profile": "P",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|86|HyperHyperLLM prompt LR 0.002|1|evaluated|2.755|15.728|0.393|0.93|30.52|0.53|22.13|2.15|

[Endpoint metrics](../../../results/86/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.75543|15.728|39.33%|0.67|
|E11.0|Swapped prompt|—|196,252|2.75798|15.768|39.29%|0.47|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said she was going to the store and she couldn&#x27;t find it.

Lucy was so excited to see what was inside. She was so excited to see what it was. She was so excited to see what it was.

The little girl was so excited to see what was inside. She was so excited to see what was inside. She was so excited to see what it was.

The little girl was so excited to see what was inside</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, but he didn&#x27;t know what to do. He was so excited to play with his friends.

Timmy&#x27;s mom said, &quot;I want to play with it?&quot; His mom said, &quot;Yes, but you want to play with it.&quot;

Timmy said, &quot;Yes, I can&#x27;t worry, but you want to play with it?&quot;

Timmy said, &quot;Yes, I can&#x27;t worry, but you want to</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and sat down. One day, she saw a big, paper and wanted to play with her friends. She was so excited to see what was.

The little girl was so excited to see what was inside. She was so excited to see what was inside. She was so excited to see what was inside. She was so excited to see what was inside.

The little girl was very excited. She was so excited to see what</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
