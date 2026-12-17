# 70 · HyperHyperLLM prompt dense

[Protocol](../../preregistration.md) · [Training record](../../../results/70/train.json) · [Observations](learnings.md)


```json
{
  "id": "70",
  "mode": "prompt",
  "levels": 2,
  "seed": 1,
  "lr": 0.001,
  "profile": "A",
  "generator": "dense"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|70|HyperHyperLLM prompt dense|1|evaluated|2.462|11.725|0.445|1.81|26.87|1.04|7.96|2.21|

[Endpoint metrics](../../../results/70/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E21.0|Dense, two generators|—|196,252|2.46172|11.725|44.46%|0.61|
|E23.0|Swapped prompt|—|196,252|2.46252|11.734|44.48%|0.38|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said she was too high. Lucy was very sad and didn&#x27;t know what to do.

Lucy was very sad and didn&#x27;t know what to do. She asked her mom if she could go to the park. Her mom said yes, but her mom said no. Lucy was sad and didn&#x27;t want to play with her.

Later that day, Lucy&#x27;s mom said, &quot;Mom, can I have a special place to play</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> went to the park to play. He saw a big, red ball. He wanted to play with it, but he was too fast.

Timmy was sad and didn&#x27;t know what to do. He asked his friend, &quot;Can I play with you?&quot; His friend said, &quot;Yes, you can&#x27;t play with me?&quot;

Timmy said, &quot;Yes, you can&#x27;t see the ball. I want to play with you.&quot;

Timmy</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients. One day, she was walking in the park when she saw a big, shiny puppy. She was so excited! She wanted to see what was inside.

The little girl was so excited! She asked her mom, &quot;What&#x27;s that?&quot;

The little girl said, &quot;I&#x27;m going to be a bit,&quot; she said. &quot;I&#x27;m going to be careful. I want to play with it.&quot;

The little</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
