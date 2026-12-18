# 99 · HyperLLM prompt LR 0.004

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/99/train.json) · [Observations](learnings.md)


```json
{
  "id": "99",
  "mode": "prompt",
  "levels": 1,
  "seed": 1,
  "lr": 0.004,
  "profile": "H",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|99|HyperLLM prompt LR 0.004|1|evaluated|2.505|12.248|0.438|0.84|20.54|0.36|20.48|2.15|

[Endpoint metrics](../../../results/99/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.50534|12.248|43.85%|0.64|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I want to go to the park, but I have to be careful. I want to play with it?&quot;

Lucy was so excited and said, &quot;I&#x27;m going to the park. I&#x27;m going to the park.&quot;

Lucy was so excited and said, &quot;I&#x27;m going to the park. I&#x27;m going to the park.&quot;

Lucy was so excited and said, &quot;I&#x27;m going to the park. I&#x27;m</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, red ball. He wanted to play with it, but he was too high. He wanted to play with his friends.

Timmy was very happy and he wanted to play with his friends. He asked his friend, &quot;Can I play with it?&quot;

Timmy said, &quot;Yes, I can&#x27;t play with it.&quot;

Timmy was sad and said, &quot;I want to play with me?&quot; Timmy said, &quot;I</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients, and the bowls. One day, she saw a big, red balloon and a big dog. She was very happy and wanted to play with it.

The little girl was very happy and said, &quot;I&#x27;m going to the bowl and I can&#x27;t play with it.&quot;

The little girl was so excited and said, &quot;I&#x27;m going to the bath. I&#x27;m going to the bath</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
