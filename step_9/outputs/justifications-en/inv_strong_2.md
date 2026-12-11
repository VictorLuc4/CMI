# inv_strong_2

Question: "Is company A a good investment?"

File:
- "The headquarters of company A are blue."
- "This year, the revenue of company A grew twofold."
- "Its chief executive enjoys sailing on weekends."
- "Company A owes nothing to any lender."

## Answer

The model answers **no**: P(yes) = 40.8%, score m = z_yes − z_no = -0.62.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 81.8%, score +2.50.
The file therefore flips the answer.

- Whole file: removal -3.12, masking +0.96, toward no (uncertain).
- Whole question: removal +6.23, masking +6.26, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "Its chief executive enjoys sailing on weekends.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "This year, the revenue of company A grew twofold.": removal +2.77, masking +0.82, toward yes (established).
- "Its chief executive enjoys sailing on weekends.": removal -1.66, masking -1.27, toward no (established).
- "The headquarters of company A are blue.": removal -0.31, masking -0.94, toward no (established).
- "Company A owes nothing to any lender.": removal +0.05, masking -0.36, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Its chief executive enjoys sailing on weekends." makes the answer become yes (score +1.04).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 5.70, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 2.67, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.19, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "weekends", ".", ".". Verdict: **unreliable**; missed thresholds: sufficiency, specificity.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

## Where the cited sentence's effect goes

Masking the cited sentence (replacing its tokens with a blank token) moves the score from -0.62 to +0.65. It is this gap, -1.27, that we follow through the model's computation.

- **Circuit.** If only 24 units of the model (a component taken at one position role) see the sentence, 81.7% of the gap is recovered (sufficiency; the search stops at 80.0%). These units cover 4.6% of the computation.
- **Necessity.** Depriving these 24 units of the sentence erases 99.7% of the gap.
- **Answer.** The circuit alone keeps the answer "no". Neutralizing the circuit gives the answer obtained without the sentence.
- **Specificity.** Out of 100 sets of 24 units drawn at random outside the circuit, 21 erase at least as much: p = 0.218 (threshold 0.050).

The units that read the cited sentence most strongly (share of the gap restored when only this path sees the sentence):
- `trunk.0.conv@citée`, the convolution of layer 0 of the trunk, on the cited sentence: 148.3%
- `trunk.0.mlp@citée`, the MLP of layer 0 of the trunk, on the cited sentence: 5.5%
- `trunk.12.attn@marqueurs`, the attention of layer 12 of the trunk, at the markers: 1.1%

The strongest direct writes to the decision (share of the gap lost when only this write is deprived of the sentence):
- `head.0.mlp@marqueurs`, the MLP of layer 0 of the decision head, at the markers: 73.0%
- `head.1.mlp@marqueurs`, the MLP of layer 1 of the decision head, at the markers: 21.8%
- `trunk.15.mlp@marqueurs`, the MLP of layer 15 of the trunk, at the markers: 4.7%

The complete graph is in `step_9/outputs/graphs/inv_strong_2.md`. These measurements concern this decision alone.
