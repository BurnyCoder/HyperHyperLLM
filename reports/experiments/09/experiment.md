# 09 · HyperHyperLLM prompt

[Protocol](../../preregistration.md) · [Training record](../../../results/09/train.json) · [Observations](learnings.md)


```json
{
  "id": "09",
  "mode": "prompt",
  "levels": 2,
  "seed": 2,
  "lr": 0.001,
  "profile": "P"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|09|HyperHyperLLM prompt|2|evaluated|3.069|21.522|0.339|0.95|28.33|0.53|19.32|2.18|

[Endpoint metrics](../../../results/09/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|3.06906|21.522|33.94%|0.70|
|E10.0|Untrained prompt model|—|196,252|7.37307|1592.512|0.32%|0.47|
|E11.0|Swapped prompt|—|196,252|3.07156|21.576|33.91%|0.45|
|E13.0|Prompt noise on Network 2|—|196,252|3.07300|21.607|33.83%|0.61|
|E13.1|Prompt noise on Network 3|—|196,252|3.07096|21.563|33.93%|0.83|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I want to go to the park, I have a big tree.&quot;

The little girl was very excited. She said, &quot;I want to go to the bush, but she was too.

The little girl&#x27;s mom said, &quot;I&#x27;m going to be careful, but it was too. I can&#x27;t worry.&quot;

The little girl was so excited and said, &quot;I&#x27;m going to be careful, but it was</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, but he was very excited. He wanted to play with his friends. He was very excited.

Timmy&#x27;s mom said, &quot;I want to go to the park, but he was too faster. I can&#x27;t worry it?&quot;

Timmy said, &quot;I want to go to the park, but he was too. He said, &quot;I want to go to the park!&quot;

The little boy said, &quot;I&#x27;m</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>. She was so excited to see what was a big, and she was very happy.

One day, she saw a big, so she decided to go to the park. She was so excited to see what was a big, but she couldn&#x27;t find it. She was so excited to see what was a big, but she couldn&#x27;t find it.

Then, she was so excited to do. She wanted to go to the park. She was so</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
