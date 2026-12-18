# 102 · HyperHyperLLM prompt LR 0.004

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/102/train.json) · [Observations](learnings.md)


```json
{
  "id": "102",
  "mode": "prompt",
  "levels": 2,
  "seed": 2,
  "lr": 0.004,
  "profile": "P",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|102|HyperHyperLLM prompt LR 0.004|2|evaluated|2.557|12.901|0.426|0.92|31.83|0.53|27.04|2.15|

[Endpoint metrics](../../../results/102/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.55730|12.901|42.64%|0.78|
|E11.0|Swapped prompt|—|196,252|2.56444|12.993|42.53%|0.53|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mommy said, &quot;Mommy, can I have to do something special.&quot;

Lucy was so excited to have a big puppy and she was very happy. She asked her mom if she could have a puppy.

&quot;I&#x27;m going to the puppy,&quot; said her mom.

&quot;I&#x27;m going to be careful. I&#x27;m going to be careful. I&#x27;m going to be careful. I&#x27;m so happy.</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny messy. He wanted to play with his friends and play with his friends.

Timmy&#x27;s mom said, &quot;Mommy, can I have a party. I want to play with it?&quot;

Timmy said, &quot;Yes, I can&#x27;t find it.&quot;

Timmy said, &quot;Yes, I can&#x27;t find it.&quot;

Timmy said, &quot;I want to play with it?&quot;

Tim</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and make a special paper. She would be fun to play with her mom and dad.

One day, Mr. She was so excited to see the puppy and she was very happy. She was so excited to see the puppy and she was so excited. She was so excited to see the puppy and she was so excited.

When she got to the puppy, she saw</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
