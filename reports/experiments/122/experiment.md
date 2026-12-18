# 122 · HyperHyperLLM prompt LR 0.016

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/122/train.json) · [Observations](learnings.md)


```json
{
  "id": "122",
  "mode": "prompt",
  "levels": 2,
  "seed": 1,
  "lr": 0.016,
  "profile": "P",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|122|HyperHyperLLM prompt LR 0.016|1|evaluated|2.525|12.496|0.429|0.96|33.13|0.53|21.23|2.15|

[Endpoint metrics](../../../results/122/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.52540|12.496|42.86%|0.80|
|E11.0|Swapped prompt|—|196,252|2.55787|12.908|42.26%|0.52|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;What&#x27;s that?&quot;

Her mom said, &quot;I&#x27;m going to the park. You can&#x27;t find it.&quot;

Her mom said, &quot;I&#x27;m going to the park. It&#x27;s a big, butterfly. It&#x27;s not a pink. It&#x27;s owner and it was amazing.

&quot;Wow, I&#x27;m going to the park. I&#x27;m going to the park!&quot; she said</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, apple. He wanted to play with his friends. He asked his mom if he could go to the park.

Timmy said, &quot;I want to play with me!&quot;

Timmy said, &quot;I want to play with me!&quot;

Timmy said, &quot;I want to play with me!&quot;

Timmy said, &quot;I want to play with me!&quot;

Timmy said, &quot;I want to play with</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and she loved to play with her friends. One day, she was playing in the park when she saw a big, apple. She was so excited to see what was inside.

The little girl was so excited to see what she was. She asked her mom, &quot;What are you doing?&quot;

The little girl said, &quot;I&#x27;m going to the park to play with the cake. It&#x27;s a big, so she decided</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
