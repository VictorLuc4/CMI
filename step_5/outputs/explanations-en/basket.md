# basket

Set: selection.

We compare two contexts that ask the same question: "Is the basket empty?". The first: "There are no apples in the basket.". The second: "There are three apples in the basket.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is -0.0. On the second, it is +0.4. The gap, first minus second, is -0.5. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "no" versus "three" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +0.4. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 94.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +1.2. -180.3% of the gap remains. The share is negative: the replacement reverses the direction of the gap. The smaller set of 77 components, measured separately on the same pair, keeps +319.4% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. Out of 100 randomly drawn groups, 3 do at least as well (p = 0.040). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +137.7% of the gap. Writing it into the other text restores +4.0% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +77.1% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.
