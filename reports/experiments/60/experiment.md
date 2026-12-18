# 60 · HyperHyperLLM token

[Protocol](../../preregistration.md) · [Training record](../../../results/60/train.json) · [Observations](learnings.md)


```json
{
  "id": "60",
  "mode": "token",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "T"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|60|HyperHyperLLM token|0|evaluated|3.006|20.208|0.356|74.37|40.07|0.55|22.48|2.20|

[Endpoint metrics](../../../results/60/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E16.0|Token, two generators|—|196,252|3.00609|20.208|35.63%|38.25|
|E17.0|Untrained token, two generators|—|196,252|7.41013|1652.649|0.13%|41.75|
|E18.0|Swapped prefix|—|195,926|4.73621|114.001|14.99%|42.09|
|E19.0|Token noise on Network 2|—|196,252|3.00971|20.282|35.52%|43.88|
|E19.1|Token noise on Network 3|—|196,252|3.00819|20.251|35.60%|56.11|
|E12.0|Frozen at prompt|—|196,252|4.69945|109.887|15.34%|0.36|

Also recorded without a loss (latency traces): E20.0.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom told her to her mom and said, &quot;I&#x27;m going to play with your toys.&quot;

The little girl was so excited to the mouse. She was so excited to see what it was. She was so excited to go to the mouse and she was so excited. She was so excited to go to the mouse and she was so excited.

The little girl was so excited to the mouse. She was so excited to help her. She</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, and he was very happy. He was so excited to go to the park. He was so excited to see what was inside.

Timmy&#x27;s mom said, &quot;I&#x27;m going to see the park. I ammma, &quot;I&#x27;m going to play with you.&quot; 

Timmy said, &quot;I&#x27;m sorry, Timmy, Timmy, I can&#x27;t find it. I will be a big, and I will be a big,</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>. One day, she was playing with her mom and said, &quot;Hi, I accidentally happy. It&#x27;s a big, so she said, &quot;I&#x27;m sorry, I&#x27;m going to play with you.&quot;

The little girl was so excited and said, &quot;I&#x27;m sorry, I&#x27;m going to play with you.&quot;

The little girl was so excited and said, &quot;I&#x27;m sorry, I&#x27;m going to play with you.&quot;</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
