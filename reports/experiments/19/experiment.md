# 19 · HN ← 02 mse

[Protocol](../../preregistration.md) · [Training record](../../../results/19/train.json) · [Observations](learnings.md)


```json
{
  "id": "19",
  "mode": "staged",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "HN",
  "parents": [
    "02"
  ],
  "loss": "mse"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|19|HN ← 02 mse|0|evaluated|2.927|18.668|0.363|0.31|12.45|0.05|32.87|1.70|

[Endpoint metrics](../../../results/19/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E05.0|Recreated decoder|02|196,252|2.92682|18.668|36.32%|2.91|

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to the park, she saw a big, and saw a big, and she was very happy.

One day, Lily saw a big, and saw a big tree. She was so excited to see what was. She wanted to play with her friends. She was so excited to see what was.

Lily was playing with her mom and said, &quot;I&#x27;m sorry, I can I have a big, but you can&#x27;t belong. I</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he saw a big, and saw a big tree. He wanted to play with his friends.

Timmy was very sad and he was very happy. He was very happy. He was so excited to play with his friends. He was so excited to play with his friends.

Tim and said, &quot;I&#x27;m sorry, I can&#x27;t to play with you.&quot; Timmy said, &quot;I&#x27;m sorry, but held it&#x27;s too. I</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients. One day, she saw a big pathone in the sky. She was so excited to the park and she was very happy.

The little girl was so excited to the little girl and she was very happy. She was so excited to the patch and she was very happy. She was so excited to see the patch and she was very happy.

The little girl was so excited to the little girl and she wanted</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
