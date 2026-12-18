# 111 · HyperLLM prompt LR 0.008

[Protocol](../../amendment-tuning.md) · [Training record](../../../results/111/train.json) · [Observations](learnings.md)


```json
{
  "id": "111",
  "mode": "prompt",
  "levels": 1,
  "seed": 1,
  "lr": 0.008,
  "profile": "H",
  "tuning": "primary"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|111|HyperLLM prompt LR 0.008|1|evaluated|2.401|11.039|0.454|0.87|21.26|0.36|21.77|2.15|

[Endpoint metrics](../../../results/111/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E09.0|Prompt|—|196,252|2.40140|11.039|45.43%|0.56|

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to her and said, &quot;Don&#x27;t worry, I will help you.&quot;

Lucy was very excited and said, &quot;I&#x27;m sorry, I&#x27;m going to be a special pink. I can&#x27;t find it.&quot;

Lucy was sad and wanted to help her mom. She asked her mom if she could go to the park. Her mom said, &quot;Don&#x27;t worry, Lucy. I want to play with you. I</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, red ball in the park. Timmy was very happy and wanted to play with his friends.

Timmy&#x27;s friend, a little boy named Timmy. Timmy was sad and wanted to play with his friends. He asked his friend, &quot;Can I play with me?&quot; Timmy said, &quot;Yes, I can&#x27;t play with it?&quot;

Timmy said, &quot;I don&#x27;t know what I can do it.&quot; Timmy was sad and didn&#x27;t want</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>ients. One day, she saw a big, red balloon. She was so excited to see what it was. She asked her mom if she could go to the park.

Then, the ball was very excited. She asked her mom if she could go to the park. Her mom said yes, but she was too fast. She said, &quot;I&#x27;m going to the park, I will be careful. I will be careful and make</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
