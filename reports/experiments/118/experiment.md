# 118 · HyperHyperLLM prompt LR 0.016

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/118/train.json) · [Observations](learnings.md)


```json
{
  "id": "118",
  "mode": "prompt",
  "levels": 2,
  "seed": 0,
  "lr": 0.016,
  "profile": "P",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|118|HyperHyperLLM prompt LR 0.016|0|evaluated|2.539|12.661|0.427|1.02|30.50|0.53|32.87|2.15|

[Endpoint metrics](../../../results/118/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.53854|12.661|42.71%|0.78|
|E11.0|Swapped prompt|—|196,252|2.59493|13.396|41.55%|0.50|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said she was too high up to her mom and said, &quot;I&#x27;m going to be amazing!&quot;

The girl was so excited. She asked her mom, &quot;What is that?&quot;

Her mom said, &quot;I&#x27;m going to be amazing!&quot;

Lucy was so excited. She said, &quot;I&#x27;m going to be a bit too. It&#x27;s a big, but it&#x27;s too. It&#x27;s a</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny dog in the park. He wanted to play with it.

Timmy was so happy to see the dog, but he couldn&#x27;t find it. He tried to catch it, but it was too high. He tried to catch it, but it was too high. He was so happy and he couldn&#x27;t find it.

After a while, he saw a big, he saw a big tree. He wanted to</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and the paws. One day, she was playing with her friends. She was so excited and wanted to go to the park.

Then, the little girl saw a big, a big tree. She was so excited to see what was inside. She asked her mom, &quot;What is that?&quot;

The little girl said, &quot;I&#x27;m going to be amazing!&quot;

The little girl was so excited. She</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
