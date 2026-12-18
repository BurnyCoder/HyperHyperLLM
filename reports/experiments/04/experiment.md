# 04 · HyperLLM prompt

[Protocol](../../preregistration.md) · [Training record](../../../results/04/train.json) · [Observations](learnings.md)


```json
{
  "id": "04",
  "mode": "prompt",
  "levels": 1,
  "seed": 0,
  "lr": 0.001,
  "profile": "H"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|04|HyperLLM prompt|0|evaluated|3.037|20.845|0.343|0.78|23.04|0.36|20.28|2.18|

[Endpoint metrics](../../../results/04/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|3.03712|20.845|34.27%|0.70|
|E10.0|Untrained prompt model|—|196,252|7.41013|1652.635|0.13%|0.42|

Also recorded without a loss (latency traces): E20.0.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;Hello, I can&#x27;t find your room.&quot;

Her mom smiled and said, &quot;I want to play with your toys.&quot;

Her mom smiled and said, &quot;I want to play with the perf. I want to play with the pet.&quot;

Max said, &quot;I want to play with the pet.&quot;

Then, the pull of the pull and said, &quot;I want</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he saw a big, and he wanted to play. He was so excited to play with his friends.

Timmy was so excited and saw a big bitcess. He was so excited to play with his friends. He was so excited and he was so excited.

Timmy was so excited and saw a big, and said, &quot;I&#x27;m going to play with the store!&quot;

His mom said, &quot;I</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>. She wanted to go to the bitches, but she was too high.

One day, she saw a big, accider. She was so excited to go to the bitcle and she was a big brelass. She was so excited and she was so excited.

Suddenly, she saw a big, and said, &quot;I&#x27;m going to the bitcoon&#x27;t belie</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
