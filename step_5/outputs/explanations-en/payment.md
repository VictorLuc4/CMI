# payment

Set: selection.

We compare two contexts that ask the same question: "Was the payment approved?". The first: "The payment was approved.". The second: "The payment was rejected.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +7.6. On the second, it is -8.0. The gap, first minus second, is +15.5. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "approved" versus "rejected" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -8.0. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +1.6. +61.6% of the gap remains. This is more than half, and it is below the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +58.5% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.
