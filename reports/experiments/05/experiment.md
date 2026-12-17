# 05 · HyperHyperLLM prompt

[Protocol](../../preregistration.md) · [Training record](../../../results/05/train.json) · [Observations](learnings.md)


```json
{
  "id": "05",
  "mode": "prompt",
  "levels": 2,
  "seed": 1,
  "lr": 0.001,
  "profile": "P"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|05|HyperHyperLLM prompt|1|evaluated|3.033|20.759|0.347|1.05|28.55|0.53|23.62|2.18|

[Endpoint metrics](../../../results/05/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|3.03298|20.759|34.69%|0.70|
|E10.0|Untrained prompt model|—|196,252|7.51073|1827.544|0.06%|0.45|
|E11.0|Swapped prompt|—|196,252|3.03457|20.792|34.66%|0.45|
|E13.0|Prompt noise on Network 2|—|196,252|3.03701|20.843|34.64%|0.58|
|E13.1|Prompt noise on Network 3|—|196,252|3.03545|20.810|34.65%|0.80|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I want to play with you. You can I have a big, but you can make it.&quot;

As they were playing, she saw a big, and said, &quot;I want to play with you. I will be careful, but you can make a big paper. Inside, a big breath.

Suddenly, a little girl named Sue came to the park. She was so excited. She</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, and the ground. He was very happy and wanted to play with his friends.

Timmy was very happy and saw a big, but he was too fast. He was very happy and he wanted to play with his friends. He was very happy and he wanted to play with his friends. He was very happy and he wanted to play with his friends.

Timmy&#x27;s mom said, &quot;I want to play with the crack.&quot;</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> the bowl. She was so happy and saw a big tree. She was so happy and she was so happy.

The little girl was so excited and she was very happy. She was so excited. She was so excited and said, &quot;I&#x27;m going to you.&quot;

The little girl was so excited. She asked, &quot;I&#x27;m going to play with the park. It&#x27;s a big tree. It&#x27;s a big tree. She was so happy</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
