# med_fit_3

Question: "Is the patient fit to run a marathon?"

File:
- "The patient has a sibling who lives in Spain."
- "The patient starts each day with tea."
- "The heart of the patient tested completely normal."
- "For five years, the patient has trained for marathons."

## Answer

The model answers **yes**: P(yes) = 93.5%, score m = z_yes − z_no = +4.44.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 92.9%, score +4.29.
So the model would already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal +0.14, masking +5.78, toward yes (established).
- Whole question: removal +6.61, masking +8.58, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "For five years, the patient has trained for marathons.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "For five years, the patient has trained for marathons.": removal +7.42, masking +9.63, toward yes (established).
- "The patient has a sibling who lives in Spain.": removal -2.46, masking +1.01, toward no (uncertain).
- "The patient starts each day with tea.": removal +1.09, masking +1.38, toward yes (established).
- "The heart of the patient tested completely normal.": removal -0.33, masking +0.20, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "For five years, the patient has trained for marathons." makes the answer become no (score -2.98).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 1.65, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.67, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.15, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "fit", "marathons", "?". Verdict: **unreliable**; missed thresholds: sufficiency.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

## Where the cited sentence's effect goes

Masking the cited sentence (replacing its tokens with a blank token) moves the score from +4.44 to -5.20. It is this gap, +9.63, that we follow through the model's computation.

- **Circuit.** If only 152 units of the model (a component taken at one position role) see the sentence, 84.6% of the gap is recovered (sufficiency; the search stops at 80.0%). These units cover 69.0% of the computation.
- **Necessity.** Depriving these 152 units of the sentence erases 100.0% of the gap.
- **Answer.** The circuit alone keeps the answer "yes". Neutralizing the circuit gives the answer obtained without the sentence.
- **Specificity.** Not measurable: the circuit has 152 units: only 64 remain outside it.

The units that read the cited sentence most strongly (share of the gap restored when only this path sees the sentence):
- `trunk.0.conv@citée`, the convolution of layer 0 of the trunk, on the cited sentence: 108.5%
- `trunk.7.mlp@options`, the MLP of layer 7 of the trunk, on the text of the options: 0.8%
- `trunk.4.mlp@marqueurs`, the MLP of layer 4 of the trunk, at the markers: 0.5%

The strongest direct writes to the decision (share of the gap lost when only this write is deprived of the sentence):
- `head.0.mlp@marqueurs`, the MLP of layer 0 of the decision head, at the markers: 85.3%
- `head.1.mlp@marqueurs`, the MLP of layer 1 of the decision head, at the markers: 19.4%
- `trunk.15.mlp@marqueurs`, the MLP of layer 15 of the trunk, at the markers: 2.0%

The complete graph is in `step_9/outputs/graphs/med_fit_3.md`. These measurements concern this decision alone.
