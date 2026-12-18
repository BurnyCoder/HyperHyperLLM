# 114 · HyperHyperLLM prompt LR 0.008

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/114/train.json) · [Observations](learnings.md)


```json
{
  "id": "114",
  "mode": "prompt",
  "levels": 2,
  "seed": 2,
  "lr": 0.008,
  "profile": "P",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|114|HyperHyperLLM prompt LR 0.008|2|evaluated|2.469|11.814|0.442|0.90|35.86|0.53|20.31|2.15|

[Endpoint metrics](../../../results/114/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.46925|11.814|44.22%|0.70|
|E11.0|Swapped prompt|—|196,252|2.48614|12.015|43.98%|0.44|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mommy said, &quot;I&#x27;m going to the park.&quot;

The little girl was so excited! She asked her mom if she could go to the park. Her mom said, &quot;I&#x27;m sorry, but be careful. I&#x27;m going to make a big patch. I&#x27;m going to the park with the path. In the park, she saw a big dog.

Lucy was so excited. She asked her mom if she could go to</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny car and wanted to play with it. He asked his mom, &quot;What&#x27;s that?&quot; His mom said, &quot;I&#x27;m sorry, but you can&#x27;t play with you?&quot;

Timmy said, &quot;Yes, I can&#x27;t play with you.&quot;

Timmy said, &quot;Yes, I can&#x27;t play with you.&quot;

Timmy said, &quot;I want to play with me?&quot;

Timmy said, &quot;Yes, I</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and passents. One day, she was playing in the park when she saw a big, shiny paper. She wanted to play with her friends.

The little girl was so excited! She asked her mom, &quot;What is that?&quot;

The little girl said, &quot;I&#x27;m going to the park.&quot;

The little girl was so excited! She ran to the park and said, &quot;I&#x27;m going to the park</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
