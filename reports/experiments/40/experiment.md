# 40 · HHN ← 16

[Protocol](../../preregistration.md) · [Training record](../../../results/40/train.json) · [Observations](learnings.md)


```json
{
  "id": "40",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "16"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|40|HHN ← 16|0|evaluated|4.094|59.988|0.184|0.25|5.89|0.05|14.90|1.67|

[Endpoint metrics](../../../results/40/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|06|196,252|4.09414|59.988|18.37%|2.42|

Aggregate perplexity is the geometric mean across target identities.

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom were pation of the she had a big fie.

&quot; her mom were pat said she had a big box of the a big cacoie.

âh the she had a big cabed. He had a big cabed of the a big bail.

&quot; the bacoie said she had a big cacoa said she had a big cabed</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big, he had a big bail. He had a big cacoa and it made it was.

&quot; him! He liononon and it were bacoa said it was.
&quot; him! He bacoa said it was.
h the monste. He had a big bacoa said it was.

&quot; him! He bacoa said</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre> of the a big of pat. But her mom were not.

&quot;er!â€y said yoa said yoa were pat.
h the monst of the she had a big box of the a big bacoie.

&quot; rea and said it was.
h the monst of the she had a big box of the a big bag of the a big bag of the a big</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
