# 94 · HyperHyperLLM prompt LR 0.004

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/94/train.json) · [Observations](learnings.md)


```json
{
  "id": "94",
  "mode": "prompt",
  "levels": 2,
  "seed": 0,
  "lr": 0.004,
  "profile": "P",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|94|HyperHyperLLM prompt LR 0.004|0|evaluated|2.546|12.752|0.429|0.88|32.39|0.53|17.50|2.15|

[Endpoint metrics](../../../results/94/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.54572|12.752|42.95%|0.67|
|E11.0|Swapped prompt|—|196,252|2.54971|12.803|42.89%|0.52|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;Mommy, I&#x27;m going to the park with it.&quot;

Lucy was so excited to help her mom. She said, &quot;I want to play with you?&quot;

Her mom said, &quot;Yes, I can&#x27;t be careful. You can&#x27;t be careful. We can&#x27;t be careful. We can&#x27;t be careful. I can&#x27;t be careful.

Lucy was so excited and said, &quot;I want to play with you</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny pile of a big, a big dog named Timmy. Timmy was very happy and wanted to play with it.

Timmy&#x27;s mom said, &quot;I want to play with you?&quot; Timmy asked. &quot;I&#x27;m going to the car.

&quot;I&#x27;m sorry, Timmy. I&#x27;m sorry, but you can&#x27;t be careful. I can&#x27;t be careful. But Timmy didn&#x27;t know what to do. Timmy was sad and wanted to</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and she loved to play with her friends.

One day, she saw a big, a big, a big, and accidentally broke. She was so excited to see the bag and started to cry. She was so excited to see the bag and she was so excited.

The girl was so excited and she started to cry. She was so excited and she started to cry. She was so excited and</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
