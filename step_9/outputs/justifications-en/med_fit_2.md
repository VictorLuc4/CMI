# med_fit_2

Question: "Can the patient safely run a marathon?"

File:
- "Every morning, the patient has a cup of tea."
- "The patient has prepared for marathons over five years."
- "All cardiac tests of the patient came back normal."
- "A brother of the patient lives in Spain."

## Answer

The model answers **yes**: P(yes) = 96.5%, score m = z_yes − z_no = +5.55.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 99.5%, score +8.84.
So the model would already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal -3.30, masking +6.78, toward no (uncertain).
- Whole question: removal +10.89, masking +9.50, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The patient has prepared for marathons over five years.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient has prepared for marathons over five years.": removal +10.41, masking +8.03, toward yes (established).
- "A brother of the patient lives in Spain.": removal -2.00, masking -0.13, toward no (established).
- "Every morning, the patient has a cup of tea.": removal +1.67, masking +1.00, toward yes (established).
- "All cardiac tests of the patient came back normal.": removal -1.40, masking +2.16, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "The patient has prepared for marathons over five years." makes the answer become no (score -4.87).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.14, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.88, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.16, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "marathons", "run", "safely". Verdict: **reliable**; missed thresholds: none.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

## Where the cited sentence's effect goes

Masking the cited sentence (replacing its tokens with a blank token) moves the score from +5.55 to -2.48. It is this gap, +8.03, that we follow through the model's computation.

- **Circuit.** If only 83 units of the model (a component taken at one position role) see the sentence, 89.1% of the gap is recovered (sufficiency; the search stops at 80.0%). These units cover 35.7% of the computation.
- **Necessity.** Depriving these 83 units of the sentence erases 100.0% of the gap.
- **Answer.** The circuit alone keeps the answer "yes". Neutralizing the circuit gives the answer obtained without the sentence.
- **Specificity.** Out of 100 sets of 83 units drawn at random outside the circuit, none erases at least as much: p = 0.010 (threshold 0.050).

The units that read the cited sentence most strongly (share of the gap restored when only this path sees the sentence):
- `trunk.0.conv@citée`, the convolution of layer 0 of the trunk, on the cited sentence: 127.3%
- `trunk.4.conv@citée`, the convolution of layer 4 of the trunk, on the cited sentence: 0.8%
- `trunk.4.mlp@contexte`, the MLP of layer 4 of the trunk, on the other sentences: 0.7%

The strongest direct writes to the decision (share of the gap lost when only this write is deprived of the sentence):
- `head.0.mlp@marqueurs`, the MLP of layer 0 of the decision head, at the markers: 98.5%
- `head.1.mlp@marqueurs`, the MLP of layer 1 of the decision head, at the markers: 32.7%
- `head.1.attn@marqueurs`, the attention of layer 1 of the decision head, at the markers: 4.5%

The complete graph is in `step_9/outputs/graphs/med_fit_2.md`. These measurements concern this decision alone.
