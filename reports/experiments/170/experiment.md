# 170 · HyperLLM prompt dense LR 0.016

[Protocol](../../amendment-tuning-extension.md) · [Training record](../../../results/170/train.json) · [Observations](learnings.md)


```json
{
  "id": "170",
  "mode": "prompt",
  "levels": 1,
  "seed": 0,
  "lr": 0.016,
  "profile": "B",
  "generator": "dense",
  "tuning": "dense",
  "extension": 2
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|170|HyperLLM prompt dense LR 0.016|0|evaluated|2.399|11.016|0.454|1.70|11.40|0.41|21.13|2.17|

[Endpoint metrics](../../../results/170/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E22.0|Dense, one generator|—|196,252|2.39934|11.016|45.37%|0.62|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to help her. She said, &quot;Mommy, what is that?&quot;

Her mom smiled and said, &quot;Yes, I can help you.&quot;

Lucy said, &quot;I&#x27;m sorry, but I can&#x27;t find it. It&#x27;s very pretty.&quot;

Lucy was so excited. She said, &quot;I&#x27;m going to the store.&quot;

Lucy was so excited and said, &quot;I&#x27;m going to the store.&quot;</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, shiny rock. He wanted to play with it, but he knew it was time to go to the rock.

Timmy&#x27;s friend, Timmy, came over to the rock and said, &quot;Timmy, you can&#x27;t play with me?&quot;

Timmy said, &quot;I want to play with it.&quot;

Timmy was sad because he was sad and didn&#x27;t know what to do. He asked his mom, &quot;Can I play</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients and singing.

One day, the little girl was walking in the park. She was so excited to see what was inside, she saw a big, blue sky. She was so excited! She ran to the kitchen and started to cry.

The girl was so excited to see the little girl and she was so excited. She ran to her mom and said, &quot;I&#x27;m going to the park.&quot;

The</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
