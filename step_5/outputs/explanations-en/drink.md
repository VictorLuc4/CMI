# drink

Set: selection.

We compare two contexts that ask the same question: "Did Anna order coffee?". The first: "Anna ordered coffee, not tea.". The second: "Anna ordered tea, not coffee.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +5.4. On the second, it is -0.5. The gap, first minus second, is +5.9. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "coffee" versus "tea" (the pieces that change from one text to the other); "tea" versus "coffee" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -0.5. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.0% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +4.4. +82.9% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +79.6% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +68.6% of the gap. Writing it into the other text restores +62.7% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +29.1% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.
