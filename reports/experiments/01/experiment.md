# 01 · HyperHyperLLM prompt

[Protocol](../../preregistration.md) · [Training record](../../../results/01/train.json) · [Observations](learnings.md)


```json
{
  "id": "01",
  "mode": "prompt",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "P"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|01|HyperHyperLLM prompt|0|evaluated|3.074|21.635|0.338|1.06|28.30|0.53|17.09|2.19|

[Endpoint metrics](../../../results/01/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|3.07430|21.635|33.81%|0.72|
|E10.0|Untrained prompt model|—|196,252|7.41013|1652.649|0.13%|0.52|
|E11.0|Swapped prompt|—|196,252|3.07580|21.667|33.82%|0.58|
|E13.0|Prompt noise on Network 2|—|196,252|3.07832|21.722|33.74%|0.70|
|E13.1|Prompt noise on Network 3|—|196,252|3.07671|21.687|33.75%|0.81|

Also recorded without a loss (latency traces): E20.0.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom told her to play with her mom. She was so excited and she didn&#x27;t know what to do.

Suddenly, she heard a big, but she was too big and she was a big, but she was too big and she was a big and she had to go. She was so excited and she couldn&#x27;t find it.

After a big, she saw a big, she saw a big, but she was too big, but she was</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, but he was too high. He was so excited to play with his friends.

Timmy was so excited to play with his friends. He was so excited to play with his friends. He was so excited and he couldn&#x27;t find it. He was so excited to see what he was.

At the mother said, &quot;I&#x27;m sorry, I can&#x27;t be a big, I can&#x27;t be a big, but it is</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>. She was so excited to her.

One day, the mum was so excited. She was so excited to her mom and said, &quot;I&#x27;m going to the store to play with the bath. It&#x27;s a big, but it was too high and it was too.

The little girl was so excited. She was so excited to her mom and said, &quot;I&#x27;m going to the perfortant to the per</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
