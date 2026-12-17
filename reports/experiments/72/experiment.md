# 72 · HyperHyperLLM prompt dense

[Protocol](../../preregistration.md) · [Training record](../../../results/72/train.json) · [Observations](learnings.md)


```json
{
  "id": "72",
  "mode": "prompt",
  "levels": 2,
  "seed": 2,
  "lr": 0.001,
  "profile": "A",
  "generator": "dense"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|72|HyperHyperLLM prompt dense|2|evaluated|2.444|11.522|0.448|1.74|23.62|1.04|8.38|2.21|

[Endpoint metrics](../../../results/72/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E21.0|Dense, two generators|—|196,252|2.44424|11.522|44.83%|0.66|
|E23.0|Swapped prompt|—|196,252|2.44446|11.524|44.82%|0.39|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mommy told her that she had to be careful. 

Lucy was so excited that she could not find her mommy. She asked her mommy if she could help her mommy. Her mommy said yes and they were going to be a little bath. 

Lucy was so excited to go to the park and said, &quot;Mommy, can I play with you, I&#x27;m going to do something special. I&#x27;m going to be amazing to</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny ball with a big ball. He wanted to play with it, but he was too high.

Timmy&#x27;s friend, Timmy, came to play with his ball. He wanted to play with his ball and play with his ball. He was very happy and wanted to play with his ball. He was very happy and said, &quot;Hi, I can&#x27;t play with you.&quot;

Timmy said, &quot;I want to play with</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and paper.

One day, she was walking in the garden, she saw a big, shiny paper. She was so excited and she ran to the paper. She was so excited and she ran to the paper.

The little girl was so excited and she ran to the paper. She was so excited and she ran to the paper. She was so excited and she ran to her mom</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
