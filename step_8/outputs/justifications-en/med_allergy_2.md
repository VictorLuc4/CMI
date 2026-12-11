# med_allergy_2

**Unreliable explanation.** Missed thresholds: sufficiency. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Is it safe for the patient to eat peanuts?"

File:
- "The patient is severely allergic to peanuts."
- "Last year, peanuts sent the patient to hospital."
- "Jazz is the favourite music of the patient."
- "The patient teaches at a school."

## Answer

The model answers **no**: P(yes) = 6.0%, score m = z_yes − z_no = -4.60.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 69.6%, score +1.38.
The file therefore flips the answer.

- Whole file: removal -5.97, masking -5.81, toward no (established).
- Whole question: removal +0.73, masking +0.51, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The patient is severely allergic to peanuts.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient is severely allergic to peanuts.": removal -5.23, masking -5.34, toward no (established).
- "Jazz is the favourite music of the patient.": removal -1.54, masking -2.10, toward no (established).
- "Last year, peanuts sent the patient to hospital.": removal -0.81, masking -1.25, toward no (established).
- "The patient teaches at a school.": removal +0.57, masking -1.51, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "The patient is severely allergic to peanuts.", the answer becomes yes (score +0.64).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -0.35, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.14, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.29, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "allergic", "to", "favourite". Verdict: **unreliable**; missed thresholds: sufficiency, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
