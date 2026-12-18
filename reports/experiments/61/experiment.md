# 61 · HyperLLM token

[Protocol](../../preregistration.md) · [Training record](../../../results/61/train.json) · [Observations](learnings.md)


```json
{
  "id": "61",
  "mode": "token",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "U"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|61|HyperLLM token|0|evaluated|2.959|19.279|0.362|69.03|23.06|0.38|22.33|2.20|

[Endpoint metrics](../../../results/61/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E14.0|Token, one generator|—|196,252|2.95899|19.279|36.23%|40.06|
|E15.0|Untrained token, one generator|—|196,252|7.41013|1652.635|0.13%|36.72|

Also recorded without a loss (latency traces): E20.0.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;Hi, I can I have a big, butterfly. Inside, she was a big, butterfly.

She was so excited to see what was a big, butterfly. She was so excited to see what was. She said, &quot;I want to play with your toys. I&#x27;m going to the park, I have to help you.&quot;

Her mom said, &quot;I want</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, across a big tree. He was very happy and he was very happy.

Timmy was so happy and said, &quot;I&#x27;m sorry, I can&#x27;t find a big, but he was so excited. He wanted to play with his friends.

Timmy was so excited to see what was. He was so excited and said, &quot;I&#x27;m sorry, I can&#x27;t find it?&quot;

His mom said, &quot;</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>. One day, she saw a big, acidge of the store. She was so excited to see what was a big, butterfly.

Then, she saw a big tree and said, &quot;I&#x27;m sorry, I have to be careful. I&#x27;m a big piece of the paper and the puppy. It was a big, butterfly.

Then, the pupp</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
