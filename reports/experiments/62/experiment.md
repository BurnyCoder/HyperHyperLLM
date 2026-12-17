# 62 · HyperHyperLLM token

[Protocol](../../preregistration.md) · [Training record](../../../results/62/train.json) · [Observations](learnings.md)


```json
{
  "id": "62",
  "mode": "token",
  "levels": 2,
  "seed": 1,
  "lr": 0.001,
  "profile": "T"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|62|HyperHyperLLM token|1|evaluated|2.970|19.490|0.363|86.11|30.84|0.55|13.73|2.20|

[Endpoint metrics](../../../results/62/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E16.0|Token, two generators|—|196,252|2.96992|19.490|36.26%|49.20|
|E17.0|Untrained token, two generators|—|196,252|7.51073|1827.544|0.06%|49.25|
|E18.0|Swapped prefix|—|195,926|4.42228|83.286|18.15%|47.56|
|E19.0|Token noise on Network 2|—|196,252|2.97357|19.562|36.26%|64.25|
|E19.1|Token noise on Network 3|—|196,252|2.97165|19.524|36.24%|54.95|
|E12.0|Frozen at prompt|—|196,252|4.40835|82.134|18.34%|0.38|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I want to play with me?&quot;

The little girl was so excited. She said, &quot;I&#x27;m going to the perfect!&quot;

The little girl was so excited. She said, &quot;I want to play with me?&quot;

The girl was so excited. She said, &quot;I&#x27;m going to the perfect!&quot;

The girl was so excited. She said, &quot;I&#x27;m going to doing the p</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he was very excited. He was very excited and he was so excited.

Timmy was so excited to go to the park. He was so happy and he wanted to play with his friends. He was so excited to go to the park, but he was too high. He was very excited and he was so excited.

Timmy was so excited to go to the park. He was so happy and he wanted to play with his</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>dy. She was so excited to see what was. She was so excited to see what was.

The little girl was so excited! She was so excited. She was so happy. She was so happy.

The girl was so excited! She was so happy. She was so happy. She was so happy.

The girl was so happy. She was so happy. She was so happy. She was so happy.

The little girl was</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
