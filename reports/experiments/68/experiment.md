# 68 · HyperHyperLLM prompt dense

[Protocol](../../preregistration.md) · [Training record](../../../results/68/train.json) · [Observations](learnings.md)


```json
{
  "id": "68",
  "mode": "prompt",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "A",
  "generator": "dense"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|68|HyperHyperLLM prompt dense|0|evaluated|2.445|11.526|0.448|2.01|22.44|1.04|17.62|2.22|

[Endpoint metrics](../../../results/68/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E21.0|Dense, two generators|—|196,252|2.44462|11.526|44.77%|0.70|
|E23.0|Swapped prompt|—|196,252|2.44509|11.532|44.81%|0.39|

Also recorded without a loss (latency traces): E24.0.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;Mommy, I want to play with it.&quot;

Lucy was so excited to see the party. She was so excited to see the party. She was so excited to see the party.

When she got to the party, she saw a big party. She was so excited! She asked her mom, &quot;Mommy, what is that?&quot;

Her mom said, &quot;Yes</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny toy car. He wanted to play with it, but he was too hot.

Timmy&#x27;s friend, Timmy, said, &quot;I want to play with you?&quot;

Timmy said, &quot;I want to play with you.&quot;

Timmy said, &quot;I want to play with me.&quot;

Timmy said, &quot;I want to play with me.&quot;

Timmy said, &quot;I want to play with me</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and a big bowl. She was so excited to see the bowl.

One day, she saw a big, shiny power. She was so excited to see the bowl. She was so excited and she started to cry. She was so excited to see the bowl.

Then she was so excited! She ran to the bowl and saw a big, apple. She was so</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
