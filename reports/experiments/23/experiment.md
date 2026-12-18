# 23 · HHN ← 15,16,17 mse

[Protocol](../../preregistration.md) · [Training record](../../../results/23/train.json) · [Observations](learnings.md)


```json
{
  "id": "23",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "15",
    "16",
    "17"
  ],
  "loss": "mse"
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|23|HHN ← 15,16,17 mse|0|evaluated|3.615|37.159|0.256|0.40|10.08|0.07|30.28|1.70|

[Endpoint metrics](../../../results/23/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|3.04485|21.007|33.88%|4.23|
|E06.1|Recreated hierarchy|06|196,252|3.96422|52.679|20.95%|3.72|
|E06.2|Recreated hierarchy|10|196,252|3.83651|46.363|21.95%|3.44|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/23/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom came to the store, she saw a big, and saw a big, so she saw a big, so she saw a big, and the pet.

As he was so excited to help the patch, the pets and the pets. The bird was so excited and said, &quot;I&#x27;m sorry, you can&#x27;t be you so you can&#x27;t be you.&quot;

Then, the little boy and said, &quot;</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he saw a big, and he was amazed. He was so excited to play with his mom and he had to play with his mom.

As they were playing, Timmy&#x27;s mom came to the park. He was so excited to see the pet and he was very excited. He was so excited to see the pet and he was very excited.

John was so excited. He was so excited and he</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> her to the store.

One day, the little girl was playing with her mom. She was so excited.

Jenie was so excited. She said, &quot;I&#x27;m ammmmmmmmer, it&#x27;s mom&#x27;s mom. Iner, it&#x27;s mom&#x27;s mom&#x27;s mom. It was amazed and it was amazed.

John was so excited. She said, &quot;</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
