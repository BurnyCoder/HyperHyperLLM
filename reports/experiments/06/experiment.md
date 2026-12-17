# 06 · Direct Transformer

[Protocol](../../preregistration.md) · [Training record](../../../results/06/train.json) · [Observations](learnings.md)


```json
{
  "id": "06",
  "mode": "direct",
  "levels": 0,
  "seed": 1,
  "lr": 0.001,
  "profile": "D"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|06|Direct Transformer|1|evaluated|2.918|18.497|0.364|0.70|9.82|0.15|18.99|1.78|

[Endpoint metrics](../../../results/06/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E01.0|Add-one bigram|—|196,252|3.43437|31.012|22.80%|0.44|
|E02.0|Direct|—|196,252|2.91763|18.497|36.40%|0.42|
|E04.0|Untrained|—|196,252|7.52983|1862.784|0.11%|0.36|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to be a big, but you can&#x27;t be a bag of the pield. I&#x27;m going to be a big, but it was too hard.

Then, the little girl was so excited to see what was. She wanted to play with her mom. She was so excited to see what was. She was a little girl. She was so excited to see what was.

The little girl was so happy</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he saw a big, but he was too high. He was very sad and he wanted to play with his friends.

Timmy was very happy and he wanted to play with his friends. He was so excited to his mom and he was very happy. He was so excited to his mom and he was very happy. He was so happy to his mom and he was very happy.

Timmy was so happy to the park, he</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ient. She was so excited to see what was.

One day she went to the park with her mom. She was so excited to see what was. She was a big, so she decided to go on the ground.

Then, she saw a big, a big, mumboxed. She was so excited to see what was. She was a big, so she decided to go to the mister how to do.</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
