# 140 · HyperHyperLLM prompt dense LR 0.0005

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/140/train.json) · [Observations](learnings.md)


```json
{
  "id": "140",
  "mode": "prompt",
  "levels": 2,
  "seed": 0,
  "lr": 0.0005,
  "profile": "A",
  "generator": "dense",
  "tuning": "dense"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|140|HyperHyperLLM prompt dense LR 0.0005|0|evaluated|2.589|13.323|0.421|1.84|24.00|1.04|26.00|2.18|

[Endpoint metrics](../../../results/140/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E21.0|Dense, two generators|—|196,252|2.58949|13.323|42.08%|0.89|
|E23.0|Swapped prompt|—|196,252|2.58972|13.326|42.09%|0.45|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mommy said she was amazing. She was so excited and she was very happy.

She was so excited to see the piece of the paper. She asked her mommy, &quot;What&#x27;s that?&quot;

Her mom said, &quot;I&#x27;m going to be a big party.&quot;

Her mom said, &quot;I&#x27;m going to be a big party.&quot;

Her mom said, &quot;I&#x27;m</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big dog named Max. He wanted to play with his friends. He wanted to play with his friends, but he didn&#x27;t know what to do.

Timmy&#x27;s friend, Timmy, came over and said, &quot;I&#x27;m going to the park touch!&quot;

Timmy was sad and said, &quot;I&#x27;m sorry, Timmy. I want to play with you.&quot;

Timmy was sad and said, &quot;I&#x27;m sorry, Timmy. I</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and she would be careful.

One day, she was walking in the park when she saw a big, a big, a big, red ball. She was so excited! She asked her mom, &quot;What are you doing?&quot;

Then, &quot;I&#x27;m sorry, but I can&#x27;t reach it.&quot;

Then, the little girl was so excited. She said, &quot;I&#x27;m going to the park!&quot;

The</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
