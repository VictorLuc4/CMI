# rain

Set: test.

We compare two contexts that ask the same question: "Is it raining in Oslo?". The first: "It is raining in Oslo.". The second: "It is snowing in Oslo.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +8.2. On the second, it is +6.5. The gap, first minus second, is +1.7. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "ra" versus "snow" (the pieces that change from one text to the other); "ining" versus "ing" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +6.5. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.0% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +9.2. +160.2% of the gap remains. This is at least the threshold used to build the set. This is more than the whole gap: the replacement amplifies it. The smaller set of 77 components, measured separately on the same pair, keeps +146.1% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.
