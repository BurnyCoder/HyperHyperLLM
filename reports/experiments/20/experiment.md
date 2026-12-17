# 20 · HN ← 06 mse

[Protocol](../../preregistration.md) · [Training record](../../../results/20/train.json) · [Observations](learnings.md)


```json
{
  "id": "20",
  "mode": "staged",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "06"
  ],
  "loss": "mse"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|20|HN ← 06 mse|0|evaluated|2.978|19.648|0.353|0.33|10.09|0.05|23.55|1.70|

[Endpoint metrics](../../../results/20/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|06|196,252|2.97795|19.648|35.25%|2.64|

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to be a big, but it was too high. I&#x27;m going to be a loud noise.

Then, the little girl was a little girl. She was so excited to see what was. She was so excited to see what was.

Then, she saw a big, a big dog came to the park. She was so happy to see what was.

Then, she saw a big,</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he saw a big, butterfly. He was very sad and he was very sad.

Timmy was very happy. He wanted to play with his mom. He was very happy and he wanted to play. He was very happy and he wanted to play. He was very happy. He was so happy to his mom and he was a new toy.

Timmy was very happy. He was very happy. He was so happy</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients. One day, she saw a big, a big, a big, a big dog. It was a big, so she had a big, but she was too scared.

Then, the girl was amazed. She was so excited to see what was. She wanted to help her mom and it was a big, but she was too scared. She was so happy to the money her mom and said, &quot;Hi</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
