# 65 · HyperLLM token

[Protocol](../../preregistration.md) · [Training record](../../../results/65/train.json) · [Observations](learnings.md)


```json
{
  "id": "65",
  "mode": "token",
  "levels": 1,
  "seed": 2,
  "lr": 0.001,
  "profile": "U"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|65|HyperLLM token|2|evaluated|2.967|19.435|0.361|60.08|25.22|0.38|15.25|2.20|

[Endpoint metrics](../../../results/65/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E14.0|Token, one generator|—|196,252|2.96707|19.435|36.15%|32.75|
|E15.0|Untrained token, one generator|—|196,252|7.37306|1592.493|0.32%|32.89|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m sorry, I want to go to the park. Inside, she arrived at the park. 

Suddenly, she heard a loud noise. She was so excited to go to the park with her mom. She was so excited to play with her mom. She was so excited and said, &quot;I&#x27;m going to go to the park. 

The little girl was so excited. She said, &quot;I&#x27;m going</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, but he was very happy. He was so excited and he wanted to play with his friends.

Timmy&#x27;s mom said, &quot;Hello, I want to play with your toys. You can&#x27;t find a big, but he was so happy. He was so happy and he wanted to play with it.

Timmy&#x27;s mom told him to the park tower. He was so excited and said, &quot;I&#x27;m going to</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients.

One day, she went to the park with her mom and dad said, &quot;I&#x27;m going to go to the park. Inside, she arrived at the pink, she would be careful. She was so excited and the park, she saw a big, and she was so excited.

The little girl was so excited and said, &quot;I&#x27;m going to go to the top.&quot;

The little girl</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
