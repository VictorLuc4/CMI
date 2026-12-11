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
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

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

By removing, from heaviest to lightest, "The patient has prepared for marathons over five years.", the answer becomes no (score -4.87).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.14, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.88, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.16, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "marathons", "run", "safely". Verdict: **reliable**; missed thresholds: none.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
