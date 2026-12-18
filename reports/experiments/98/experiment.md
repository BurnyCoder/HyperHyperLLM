# 98 · HyperHyperLLM prompt LR 0.004

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/98/train.json) · [Observations](learnings.md)


```json
{
  "id": "98",
  "mode": "prompt",
  "levels": 2,
  "seed": 1,
  "lr": 0.004,
  "profile": "P",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|98|HyperHyperLLM prompt LR 0.004|1|evaluated|2.556|12.887|0.428|0.87|26.44|0.53|16.11|2.15|

[Endpoint metrics](../../../results/98/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.55624|12.887|42.79%|0.64|
|E11.0|Swapped prompt|—|196,252|2.56048|12.942|42.72%|0.48|

[Earlier interrupted attempt](../../../results/98/failure.json). Resource samples cover the latest process only.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;Mommy, can I have to go to the park with you.&quot;

Mommy was so excited to go to the park and seek. She was so excited to see the park, but she was too high. She was so excited to see the park, she saw a big tree. She was so excited to see the bird.

Mommy was so excited to see the bird. She was so excited to see the bird. She</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, red ball in the park. He wanted to play with his friends.

Timmy was sad and asked his mom if he could play with his toys. Timmy was sad and said, &quot;I want to play with it!&quot;

Timmy was sad and said, &quot;I want to play with it!&quot;

Timmy and his mom said, &quot;Yes, I can&#x27;t go to the park. I want to play with it.&quot;

</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients. One day, she was walking in the bush when she saw a big, a big, ant. She was so excited that she wanted to try it.

The girl was so excited to see the bowl and she started to cry. She was so excited to see the girl. She was so excited to see the girl. She was so excited to see the girl.

The girl was so excited to see the girl.</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
