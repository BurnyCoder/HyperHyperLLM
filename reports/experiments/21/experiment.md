# 21 · HN ← 10 mse

[Protocol](../../preregistration.md) · [Training record](../../../results/21/train.json) · [Observations](learnings.md)


```json
{
  "id": "21",
  "mode": "staged",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "10"
  ],
  "loss": "mse"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|21|HN ← 10 mse|0|evaluated|2.970|19.488|0.353|0.33|8.82|0.05|16.90|1.70|

[Endpoint metrics](../../../results/21/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|10|196,252|2.96979|19.488|35.27%|2.70|

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I amboard, I&#x27;m a big, a big bit. I will help you. I have a big, a little girl.

One day, the little girl was very happy. She was very happy. She was so happy. She was so happy and said, &quot;I&#x27;m a big, I&#x27;m a big, pink. I can&#x27;t belie.&quot;

The little girl was so excited and said,</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> was playing with his friends. He was very excited and he was very happy.

Timmy was very happy. He was very happy. He was very excited.

Timmy was very happy. He was very happy. He was very happy.

Timmy was very happy. He was very happy. He was very happy.

Timmy was very happy. He was very happy. He was very happy.

He asked his mom, &quot;</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>. One day, she saw a big bit in the park. The little girl was so excited to see what she was.

The little girl was so excited. She asked her mom, &quot;I&#x27;m a big, butterfly. I&#x27;m a little girl. The little girl was so happy. She said, &quot;I&#x27;m a little girl. I&#x27;m a little girl. I&#x27;m a little girl.

The little girl was so excited. She</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
