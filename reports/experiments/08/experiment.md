# 08 · HyperLLM prompt

[Protocol](../../preregistration.md) · [Training record](../../../results/08/train.json) · [Observations](learnings.md)


```json
{
  "id": "08",
  "mode": "prompt",
  "levels": 1,
  "seed": 1,
  "lr": 0.001,
  "profile": "H"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|08|HyperLLM prompt|1|evaluated|2.978|19.651|0.358|0.93|18.66|0.36|21.51|2.18|

[Endpoint metrics](../../../results/08/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.97814|19.651|35.76%|0.67|
|E10.0|Untrained prompt model|—|196,252|7.51073|1827.553|0.07%|0.45|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I don&#x27;t know what&#x27;s accidentally, but you can&#x27;t get it. Inside, but it was too hard.

Suddenly, she saw a big tree. She was very excited and she wanted to help her. She was so excited to play with her. She was so excited to play with her. She was so excited to play with her.

Suddenly, she saw a big, she saw a</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, but he was too heavorite. He was so excited and he wanted to play with his friends.

Timmy was so excited and he was very happy. He was so excited to play with his friends. He was so excited to play with his friends. He was so excited to play with his friends. He was so excited to play with his friends.

Timmy was so excited to play with his friends. He was so</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>i. One day, she saw a big, shelfly and she had a big pence. She was so excited and she had a big puppy. She was so excited and she had a big pence. She was so excited and she had a big pence. She was so excited and she had a big and she had a big pence. She was so excited!

The little girl was so excited. She</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
