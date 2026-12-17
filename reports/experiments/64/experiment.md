# 64 · HyperHyperLLM token

[Protocol](../../preregistration.md) · [Training record](../../../results/64/train.json) · [Observations](learnings.md)


```json
{
  "id": "64",
  "mode": "token",
  "levels": 2,
  "seed": 2,
  "lr": 0.001,
  "profile": "T"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|64|HyperHyperLLM token|2|evaluated|2.998|20.049|0.357|64.79|41.26|0.55|15.15|2.21|

[Endpoint metrics](../../../results/64/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E16.0|Token, two generators|—|196,252|2.99818|20.049|35.67%|36.64|
|E17.0|Untrained token, two generators|—|196,252|7.37307|1592.512|0.32%|36.78|
|E18.0|Swapped prefix|—|195,926|4.42871|83.823|18.35%|36.97|
|E19.0|Token noise on Network 2|—|196,252|3.00209|20.128|35.58%|42.14|
|E19.1|Token noise on Network 3|—|196,252|3.00036|20.093|35.59%|62.80|
|E12.0|Frozen at prompt|—|196,252|4.36748|78.845|18.77%|0.59|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to the park. I&#x27;m going to the park and pulled it.&quot;

One day, Lucy went to the park and saw a big tree. She was so excited to see what it was. She was so excited to see what it was. She was so excited to see what it was.

Then, she saw a big, and she was very happy. She was so excited to see what it was. She</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, but he was very happy. He was very happy and he was very happy.

Timmy&#x27;s mom said, &quot;I&#x27;m going to the park. You can&#x27;t be careful and it was a big, but he was very happy. He was very happy and said, &quot;Yes, I can&#x27;t be careful. I can&#x27;t be careful and it was a big, and he was very happy.

The little girl was very happy and said</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ient. She was very excited to see what was inside.

One day, she saw a big bush and saw a big tree. She was so excited to see what was inside. She was so excited to see the tree and said, &quot;I&#x27;m going to be across the crap. Inside the babye and said, &quot;Yes, I can&#x27;t be across the countain. I</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
