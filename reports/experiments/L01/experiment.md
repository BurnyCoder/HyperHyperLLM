# L01 · HyperHyperLLM prompt large

[Protocol](../../preregistration.md) · [Training record](../../../results/L01/train.json) · [Observations](learnings.md)


```json
{
  "id": "L01",
  "mode": "prompt",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "L1",
  "large": true
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|L01|HyperHyperLLM prompt large|0|evaluated|2.520|12.432|0.438|5.24|32.74|0.64|24.75|2.12|

[Endpoint metrics](../../../results/L01/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|scale|Larger decoder|—|196,252|2.52025|12.432|43.83%|2.98|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said she could go on a bench.

One day, Lucy went to the park with her mom. She saw a big, red ball. She asked her mom, &quot;Mommy, can I have a bench?&quot; Her mom said, &quot;Yes, I can&#x27;t get a bench. I can&#x27;t be careful.&quot;

Lucy was so excited. She asked her mom, &quot;What&#x27;s a bench, you can you</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> went to the park to play with his friends. Timmy was very happy and he was very happy.

Timmy&#x27;s mom asked his mom if he could go to the park. Timmy said yes and said, &quot;I want to play with you, Timmy. I want to play with it.&quot; Timmy was sad and didn&#x27;t want to play with his friends.

Timmy&#x27;s mom said, &quot;No, Timmy! I want to play with it.&quot;

</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and singing. She was so excited to see what was happening.

One day, she was playing in the park when she saw a big, shiny paw on the ground. She was so excited! She ran to the tree and started to cry. She was so excited!

Then, she saw a big, shiny paw on the ground. She was so excited! She ran to the tree and said,</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
