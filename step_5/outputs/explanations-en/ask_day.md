# ask_day

Set: selection.

We compare two questions about the same context "The meeting was moved to Friday.". The first asks: "Is the meeting on Friday?". The second: "Is the meeting on Monday?".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +4.0. On the second, it is -0.5. The gap, first minus second, is +4.5. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "Friday" versus "Monday" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -0.5. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 94.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +0.2. +14.7% of the gap remains. This is less than half of the gap: this set does not carry most of it. The smaller set of 77 components, measured separately on the same pair, keeps +81.6% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +69.0% of the gap. Writing it into the other text restores +67.7% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +23.1% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.
