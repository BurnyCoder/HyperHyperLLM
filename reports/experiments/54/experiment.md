# 54 · HyperHyperLLM static

[Protocol](../../preregistration.md) · [Training record](../../../results/54/train.json) · [Observations](learnings.md)


```json
{
  "id": "54",
  "mode": "static",
  "levels": 2,
  "seed": 1,
  "lr": 0.001,
  "profile": "HH"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|54|HyperHyperLLM static|1|evaluated|3.037|20.837|0.347|0.93|7.24|0.16|20.53|1.95|

[Endpoint metrics](../../../results/54/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E03.0|Static|—|196,252|3.03673|20.837|34.71%|0.70|
|E04.0|Untrained|—|196,252|7.51073|1827.544|0.06%|0.39|
|E08.0|Static noise on Network 2|—|196,252|3.04094|20.925|34.57%|0.58|
|E08.1|Static noise on Network 3|—|196,252|3.03908|20.886|34.65%|0.70|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;Hi, I can I have a big tree!&quot;

One day, she saw a big, and said, &quot;I&#x27;m going to play with me?&quot;

Her mom said, &quot;I don&#x27;t know what to do you. I want to play with it?&quot;

The little girl was so excited. She was so excited. She was so excited and said, &quot;I don&#x27;t be careful, I can&#x27;t be careful. I</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, and the ground. He was very happy and wanted to play with his friends. He was very happy and he wanted to play with his friends.

Timmy was very happy and saw a big, but he was too small. He was very happy and he wanted to play with his friends. He was so excited and he was very happy. He was very happy and he wanted to play with his friends.

Timmy was very happy and he</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> and he was a big tree.

One day, the little girl saw a big tree. She was very happy and started to play with. She was so excited and saw a big tree. She was so happy and she was very happy.

The little girl was so excited. She was so excited and saw a big tree. She was so excited and she was very happy. She was so happy and she was very happy.

The girl was so excited</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
