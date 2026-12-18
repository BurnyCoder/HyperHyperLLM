# 106 · HyperHyperLLM prompt LR 0.008

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/106/train.json) · [Observations](learnings.md)


```json
{
  "id": "106",
  "mode": "prompt",
  "levels": 2,
  "seed": 0,
  "lr": 0.008,
  "profile": "P",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|106|HyperHyperLLM prompt LR 0.008|0|evaluated|2.471|11.837|0.442|0.89|35.39|0.53|24.13|2.15|

[Endpoint metrics](../../../results/106/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.47122|11.837|44.15%|0.61|
|E11.0|Swapped prompt|—|196,252|2.48102|11.953|44.00%|0.41|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said she had to be careful.

Later that day she was so excited! She asked her mom if she could go to the park to play with her. Lucy said yes, &quot;Don&#x27;t worry, I can&#x27;t worry, Lucy. I&#x27;m going to the park to play with it.

Later that day, Lucy&#x27;s mom gave her a big hug. She was so excited and she started to cry. She was</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, a big dog named Max. Max was very happy and wanted to play with it.

Timmy&#x27;s friend, Sammy, came to the dog. He said, &quot;Let&#x27;s go to the park, I will help you.&quot;

Sam was sad and said, &quot;I want to play with me?&quot;

His mom said, &quot;Yes, I can help you.&quot;

So, they went to the park and saw a</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and the babys. She was so excited to see the baby.

One day, she went to the park to play with her friends. She saw a big, a big, a big, and a big bit. She wanted to play with it. She asked her mom if she could go.

Then, the baby was very happy and she wanted to play with her. She asked her mom if she</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
