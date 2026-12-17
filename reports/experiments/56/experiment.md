# 56 · HyperHyperLLM static

[Protocol](../../preregistration.md) · [Training record](../../../results/56/train.json) · [Observations](learnings.md)


```json
{
  "id": "56",
  "mode": "static",
  "levels": 2,
  "seed": 2,
  "lr": 0.001,
  "profile": "HH"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|56|HyperHyperLLM static|2|evaluated|3.071|21.560|0.339|0.78|8.68|0.16|15.40|1.95|

[Endpoint metrics](../../../results/56/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E03.0|Static|—|196,252|3.07085|21.560|33.90%|0.55|
|E04.0|Untrained|—|196,252|7.37307|1592.512|0.32%|0.36|
|E08.0|Static noise on Network 2|—|196,252|3.07495|21.649|33.79%|0.49|
|E08.1|Static noise on Network 3|—|196,252|3.07289|21.604|33.87%|0.69|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I want to go to the park, I have a big tree.&quot;

The little girl was very excited. She said, &quot;I want to go to the bush, but she was too.

The little girl&#x27;s mom and said, &quot;I&#x27;m going to be careful, I have to be careful. I can&#x27;t worry.&quot;

The little girl was very excited and said, &quot;I&#x27;m going to be careful, but</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, but he was very happy. He was very excited. He was very excited.

Timmy was very excited. He wanted to play with his friends. He was very happy. He was so excited to see what was very happy. He was so happy to play with his friends. He was so excited to play with his friends.

The little girl was so excited to help him. He was so excited to help him and said, &quot;H</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>. She was so excited to see what was a big, but she was too faster.

One day, she saw a big, a little girl named Lily&#x27;s friend. She was so excited to see what was a big, but she was too. She wanted to go to the park and said, &quot;I want to go to the park, I can&#x27;t worry.

The little girl&#x27;s mom and said, &quot;I&#x27;m going to be careful,</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
