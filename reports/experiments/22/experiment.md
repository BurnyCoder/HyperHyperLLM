# 22 · HHN ← 19,20,21

[Protocol](../../preregistration.md) · [Training record](../../../results/22/train.json) · [Observations](learnings.md)


```json
{
  "id": "22",
  "mode": "staged",
  "levels": 2,
  "seed": 0,
  "lr": 0.001,
  "profile": "HH",
  "parents": [
    "19",
    "20",
    "21"
  ]
}
```

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|22|HHN ← 19,20,21|0|evaluated|3.560|35.165|0.260|0.42|12.14|0.07|21.80|1.67|

[Endpoint metrics](../../../results/22/eval.json)

|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|
|---|---|---|---:|---:|---:|---:|---:|
|E06.0|Recreated hierarchy|02|196,252|3.00281|20.142|34.58%|3.06|
|E06.1|Recreated hierarchy|06|196,252|3.76389|43.116|23.48%|2.66|
|E06.2|Recreated hierarchy|10|196,252|3.91345|50.071|20.00%|2.45|

Aggregate perplexity is the geometric mean across target identities.

The examples below are the first three of 9 recorded, from target index 0 (targets 0, 1, 2 are in [eval.json](../../../results/22/eval.json)).

**prompt**

<pre>Once there was a little girl named Lucy. She wanted to watch a movie but there was no TV in her house. But then her</pre>

**output**

<pre> mom said, &quot;I&#x27;m going to play with you!&quot; 

The little girl was so excited to play with her mom. &quot;I&#x27;m going to play with you!&quot; 

Jack was so excited to help. &quot;I&#x27;m sorry, I can&#x27;t to play with you.&quot; 

John was so excited and said, &quot;I&#x27;m sorry, I can&#x27;t be you.&quot; 

Then, &quot;I&#x27;m sorry, I&#x27;m going to play with</pre>

**reference**

<pre> mommy said, &quot;Let&#x27;s go to the movies!&quot;

When they arrived, Lucy saw a big, shiny box. It had a big, shiny screen in the front. Lucy was so excited! She wanted to touch the screen, but her mommy said, &quot;No, Lucy. That&#x27;s a movie screen. You can&#x27;t touch it.&quot;

But then something surprising</pre>

**prompt**

<pre>Once upon a time, there was a little boy named Timmy. He had a big head and loved to play with his friends. One day, he</pre>

**output**

<pre> saw a big dog named Timmy&#x27;s toy car. He wanted to play with his mom and dad. He was very happy and he was very happy.

Timmy&#x27;s mom said, &quot;I don&#x27;t you do you do you doing?&quot; Timmy said, &quot;I don&#x27;t want to play with you?&quot; His mom said, &quot;I&#x27;m going to play with you!&quot; His mom said, &quot;I&#x27;m sorry, Timmy. We can&#x27;t to play with you.&quot;
</pre>

**reference**

<pre> wanted to invite his friend Billy to come over and play with him. So, he went to Billy&#x27;s house and knocked on the door. Billy&#x27;s mom answered the door and Timmy asked if Billy could come over and play. Billy&#x27;s mom said yes and Timmy was very happy.

When they got to Timmy&#x27;s house, they played with toys and had lots of fun. But then, Timmy ac</pre>

**prompt**

<pre>Once there was a girl who liked to bake in her kitchen. Every day she would gather all of her ingred</pre>

**output**

<pre>iver. One day, she saw a big pathermer. The little girl was very happy. The girl was very happy. The girl was very happy. The girl was very happy. The girl was very happy. The girl was very happy. The girl was very happy. The girl was very sad. The girl was very happy. The girl was very sad. The girl was very sad. The girl was very happy. The girl was very sad. The</pre>

**reference**

<pre>ients and mix them together with a spoon. Then she would put the dough in the oven and make delicious treats.

One day she decided to play a game with her treats. She could make a different shape with each one. She cut the cookies different way and made shapes like stars, circles</pre>
