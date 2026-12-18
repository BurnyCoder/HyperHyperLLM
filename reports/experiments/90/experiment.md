# 90 · HyperHyperLLM prompt LR 0.002

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/90/train.json) · [Observations](learnings.md)


```json
{
  "id": "90",
  "mode": "prompt",
  "levels": 2,
  "seed": 2,
  "lr": 0.002,
  "profile": "P",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|90|HyperHyperLLM prompt LR 0.002|2|evaluated|2.767|15.906|0.391|0.97|30.67|0.53|23.73|2.15|

[Endpoint metrics](../../../results/90/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.76669|15.906|39.08%|0.70|
|E11.0|Swapped prompt|—|196,252|2.77145|15.982|39.00%|0.47|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to her mom and said, &quot;I&#x27;m going to be careful. You can&#x27;t find a big tree.&quot;

Her mom said, &quot;I&#x27;m going to be careful. You can&#x27;t find it.&quot;

Suddenly, a little girl came to the park. She was so excited and said, &quot;I&#x27;m going to be careful. I&#x27;m going to be careful. I&#x27;m going to be careful. Inside, she was so excited to</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, red ball in the sky. He wanted to play with his friends and he wanted to play with his friends.

Timmy&#x27;s mom said, &quot;Why are you?&quot;

Timmy said, &quot;Yes, I can&#x27;t worry, but he did not touch it. It&#x27;s play with it.&quot; Timmy was so happy and he was very happy. He was so happy. He wanted to play with his friends.

Tim</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>dy bear. One day, she saw a big, shiny bowl and wanted to play with her. She was so excited and said, &quot;I&#x27;m going to be amazing?&quot;

The little girl was so excited. She said, &quot;I&#x27;m going to be careful. I want to go to the park, but she was too high and she was very happy. She was so excited!

The little girl was so excited! She was</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
