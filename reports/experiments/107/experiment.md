# 107 · HyperLLM prompt LR 0.008

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/107/train.json) · [Observations](learnings.md)


```json
{
  "id": "107",
  "mode": "prompt",
  "levels": 1,
  "seed": 0,
  "lr": 0.008,
  "profile": "H",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|107|HyperLLM prompt LR 0.008|0|evaluated|2.390|10.919|0.458|0.72|23.43|0.36|18.57|2.15|

[Endpoint metrics](../../../results/107/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.39048|10.919|45.75%|0.66|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to her and said, &quot;I&#x27;m sorry, Lucy. I will help you.&quot;

Lucy was so excited! She asked her mom if she could go to the store. Her mom said yes and they were very happy. She said yes, but she didn&#x27;t want to play with her toys.

Lucy was so excited to see the party. She put on her toys and put it on her favorite toy</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny ball in the park. He wanted to play with it, but he didn&#x27;t know what to do.

Timmy&#x27;s mom came to the park and said, &quot;I&#x27;m sorry, Timmy. I want to play with you?&quot;

Timmy said, &quot;Yes, I can&#x27;t play with it. I will help you.&quot; Timmy was sad and said, &quot;I don&#x27;t know what to do. I want to play with you?&quot;</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients. One day, she was walking in the cake and she saw a big cake. She was so excited! She wanted to help her mommy and daddy.

The little girl was so excited to see the cake. She asked her mommy, &quot;What is that?&quot;

The little girl said, &quot;I&#x27;m going to the cake. It&#x27;s a big, butterfly. I will help you.&quot;

The little</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
