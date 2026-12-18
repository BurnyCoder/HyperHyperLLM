# 115 · HyperLLM prompt LR 0.008

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/115/train.json) · [Observations](learnings.md)


```json
{
  "id": "115",
  "mode": "prompt",
  "levels": 1,
  "seed": 2,
  "lr": 0.008,
  "profile": "H",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|115|HyperLLM prompt LR 0.008|2|evaluated|2.393|10.947|0.457|0.83|21.77|0.36|25.02|2.15|

[Endpoint metrics](../../../results/115/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.39302|10.947|45.69%|0.67|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said she had to go to the park. She was so excited and she ran to the park.

When she got to the park, she saw a big tree. She was so excited! She ran to the tree and said, &quot;Hello, I can&#x27;t believe it.&quot;

Then, Lucy was so happy. She was so excited to see the tree. She ran to the tree and started to cry. She was so happy</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, red ball in the park. He wanted to play with his friends.

Timmy&#x27;s friend, Timmy, came over to play. He asked his friend, Timmy, &quot;Can I play with me?&quot; His friend said, &quot;I want to play with me?&quot;

Timmy said, &quot;Yes, I can help you.&quot; Timmy was sad and said, &quot;I want to play with you.&quot;

Timmy and Timmy went to the</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and drinks. One day, she was walking in the park when she saw a big, apple. She was so excited! She wanted to see what was inside the voice.

Then, she saw a big, red balloon and a big smile. She was so excited! She ran to the park and said, &quot;Hello, I can&#x27;t believe it.&quot;

Then,</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
