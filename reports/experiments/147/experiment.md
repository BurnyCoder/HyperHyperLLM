# 147 · HyperLLM prompt LR 0.032

[Protocol](../../amendment-tuning-extension.md) · [Training record](../../../results/147/train.json) · [Observations](learnings.md)


```json
{
  "id": "147",
  "mode": "prompt",
  "levels": 1,
  "seed": 0,
  "lr": 0.032,
  "profile": "H",
  "tuning": "primary",
  "extension": 1
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|147|HyperLLM prompt LR 0.032|0|evaluated|2.469|11.810|0.440|1.02|17.91|0.36|34.08|2.14|

[Endpoint metrics](../../../results/147/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.46894|11.810|43.98%|0.76|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said no.

&quot;Mommy, I&#x27;m going to the park,&quot; her mom said.

&quot;I&#x27;m sorry, Mommy,&quot; her mom said.

&quot;I&#x27;m sorry, Mommy,&quot; said her mom.

&quot;I&#x27;m sorry, Mommy. I&#x27;m going to help you help me?&quot; she asked.

&quot;I&#x27;m sorry, Mommy,&quot; her mom said.

&quot;I&#x27;m sorry, Mommy,&quot; said</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, red ball in the park. The ball was very happy and said, &quot;Hi, Timmy. I will help you.&quot;

Timmy was very happy and said, &quot;I&#x27;m sorry, Timmy. I want to play with you?&quot;

Timmy said, &quot;I&#x27;m sorry, Timmy. I want to play with you?&quot;

Timmy said, &quot;I&#x27;m sorry, Timmy. I want to play with you?&quot;

Tim</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and the path. She was so excited to see what she could do.

One day, she decided to go to the park. She saw a big, blue bird and the birds were very excited. She was so excited! She was so excited!

The bird was so excited! She was so excited! She was so excited! She was so excited! She was so excited!

The bird was so excited! She</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
