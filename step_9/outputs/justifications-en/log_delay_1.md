# log_delay_1

Question: "Will the delivery arrive on time?"

File:
- "The driver is called Marco."
- "A storm has closed the only road to the town."
- "The parcel contains books."
- "The delivery truck broke down this morning."

## Answer

The model answers **no**: P(yes) = 15.3%, score m = z_yes − z_no = -2.86.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 85.7%, score +2.99.
The file therefore flips the answer.

- Whole file: removal -5.84, masking +0.25, toward no (uncertain).
- Whole question: removal +3.84, masking -0.58, toward yes (uncertain).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The delivery truck broke down this morning.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The parcel contains books.": removal +3.14, masking +1.47, toward yes (established).
- "The driver is called Marco.": removal +1.84, masking -0.10, toward yes (uncertain).
- "The delivery truck broke down this morning.": removal -1.73, masking -1.02, toward no (established).
- "A storm has closed the only road to the town.": removal +0.34, masking +1.43, toward yes (established).

## Flip

Removing the 1 sentence that supports the answer ("The delivery truck broke down this morning.") does not change it (final score -1.13).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.91, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.61, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): -0.20, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "delivery", "delivery", "Marco". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

## Where the cited sentence's effect goes

Masking the cited sentence (replacing its tokens with a blank token) moves the score from -2.86 to -1.84. It is this gap, -1.02, that we follow through the model's computation.

- **Circuit.** If only 28 units of the model (a component taken at one position role) see the sentence, 84.2% of the gap is recovered (sufficiency; the search stops at 80.0%). These units cover 7.6% of the computation.
- **Necessity.** Depriving these 28 units of the sentence erases 99.3% of the gap.
- **Answer.** The circuit alone keeps the answer "no". Neutralizing the circuit gives the answer obtained without the sentence.
- **Specificity.** Out of 100 sets of 28 units drawn at random outside the circuit, 41 erase at least as much: p = 0.416 (threshold 0.050).

The units that read the cited sentence most strongly (share of the gap restored when only this path sees the sentence):
- `trunk.0.conv@délimiteurs`, the convolution of layer 0 of the trunk, at the delimiters: 41.1%
- `trunk.6.mlp@citée`, the MLP of layer 6 of the trunk, on the cited sentence: 11.0%
- `trunk.5.mlp@contexte`, the MLP of layer 5 of the trunk, on the other sentences: 10.1%

The strongest direct writes to the decision (share of the gap lost when only this write is deprived of the sentence):
- `head.0.mlp@marqueurs`, the MLP of layer 0 of the decision head, at the markers: 72.1%
- `head.1.mlp@marqueurs`, the MLP of layer 1 of the decision head, at the markers: 57.1%
- `trunk.14.mlp@marqueurs`, the MLP of layer 14 of the trunk, at the markers: 4.3%

The complete graph is in `step_9/outputs/graphs/log_delay_1.md`. These measurements concern this decision alone.
