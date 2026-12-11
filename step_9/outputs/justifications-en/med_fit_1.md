# med_fit_1

Question: "Is the patient fit to run a marathon?"

File:
- "The heart tests of the patient are all normal."
- "The patient has a brother in Spain."
- "The patient has trained for marathons for five years."
- "The patient drinks tea every morning."

## Answer

The model answers **yes**: P(yes) = 92.5%, score m = z_yes − z_no = +4.19.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 92.9%, score +4.29.
So the model would already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal -0.10, masking +5.83, toward no (uncertain).
- Whole question: removal +8.52, masking +7.25, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The patient has trained for marathons for five years.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient has trained for marathons for five years.": removal +6.83, masking +7.49, toward yes (established).
- "The patient drinks tea every morning.": removal +1.07, masking +0.62, toward yes (established).
- "The patient has a brother in Spain.": removal -0.54, masking +0.94, toward no (uncertain).
- "The heart tests of the patient are all normal.": removal -0.34, masking -0.54, toward no (established).

## Flip

Removing, from heaviest to lightest, "The patient has trained for marathons for five years." makes the answer become no (score -2.63).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 1.42, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.63, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.16, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "fit", "marathons", "?". Verdict: **unreliable**; missed thresholds: sufficiency.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

## Where the cited sentence's effect goes

Masking the cited sentence (replacing its tokens with a blank token) moves the score from +4.19 to -3.30. It is this gap, +7.49, that we follow through the model's computation.

- **Circuit.** If only 168 units of the model (a component taken at one position role) see the sentence, 80.3% of the gap is recovered (sufficiency; the search stops at 80.0%). These units cover 74.6% of the computation.
- **Necessity.** Depriving these 168 units of the sentence erases 100.0% of the gap.
- **Answer.** The circuit alone keeps the answer "yes". Neutralizing the circuit gives the answer obtained without the sentence.
- **Specificity.** Not measurable: the circuit has 168 units: only 48 remain outside it.

The units that read the cited sentence most strongly (share of the gap restored when only this path sees the sentence):
- `trunk.0.conv@citée`, the convolution of layer 0 of the trunk, on the cited sentence: 83.9%
- `trunk.4.mlp@contexte`, the MLP of layer 4 of the trunk, on the other sentences: 4.1%
- `trunk.4.mlp@options`, the MLP of layer 4 of the trunk, on the text of the options: 4.1%

The strongest direct writes to the decision (share of the gap lost when only this write is deprived of the sentence):
- `head.0.mlp@marqueurs`, the MLP of layer 0 of the decision head, at the markers: 84.3%
- `head.1.mlp@marqueurs`, the MLP of layer 1 of the decision head, at the markers: 31.6%
- `head.1.attn@marqueurs`, the attention of layer 1 of the decision head, at the markers: 3.3%

The complete graph is in `step_9/outputs/graphs/med_fit_1.md`. These measurements concern this decision alone.
