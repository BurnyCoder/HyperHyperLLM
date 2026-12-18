# 156 · HyperLLM static LR 0.032

[Protocol](../../amendment-tuning-extension.md) · [Training record](../../../results/156/train.json) · [Observations](learnings.md)


```json
{
  "id": "156",
  "mode": "static",
  "levels": 1,
  "seed": 0,
  "lr": 0.032,
  "profile": "D",
  "tuning": "static",
  "extension": 1
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|156|HyperLLM static LR 0.032|0|evaluated|2.466|11.771|0.441|0.87|7.48|0.15|28.44|1.92|

[Endpoint metrics](../../../results/156/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E03.0|Static|—|196,252|2.46566|11.771|44.13%|0.80|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to her mom and said, &quot;Mommy, can I have a special pink purple?&quot;

Her mom said, &quot;Yes, you can&#x27;t be scared. I want to play with you?&quot;

Her mom said, &quot;Yes, you can&#x27;t be scared. I want to play with you?&quot;

Her mom said, &quot;Yes, you can&#x27;t be scared. I want to play with you.&quot;

Lucy</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, red balloon. He wanted to play with his friends.

Timmy&#x27;s friend, Timmy, came to visit his friend, a little boy named Sammy. Timmy was sad because he wanted to play with his friends. He asked his friend, Timmy, &quot;Can I play with me?&quot;

Timmy said, &quot;Yes, I can help you.&quot;

Timmy said, &quot;Yes, I can help you.&quot;</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ible things. One day, she was walking in the park, she saw a big tree. She was so excited! She was so excited!

The little girl was so excited! She ran to the tree and saw a big tree. She was so excited! She ran to the tree and saw a big tree. She was so happy. She ran to the tree and said, &quot;Hello, I can&#x27;t find it. I&#x27;m scared, but it</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
