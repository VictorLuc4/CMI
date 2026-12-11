# med_allergy_3

**Unreliable explanation.** Missed thresholds: necessity, specificity. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Can the patient safely eat peanuts?"

File:
- "The patient is a teacher."
- "After eating peanuts last year, the patient ended up in hospital."
- "The patient enjoys listening to jazz."
- "The patient suffers from a strong allergy to peanuts."

## Answer

The model answers **no**: P(yes) = 1.5%, score m = z_yes − z_no = -6.98.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 69.8%, score +1.39.
The file therefore flips the answer.

- Whole file: removal -8.37, masking -5.03, toward no (established).
- Whole question: removal -5.68, masking -2.83, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The patient suffers from a strong allergy to peanuts.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient suffers from a strong allergy to peanuts.": removal -3.25, masking -5.11, toward no (established).
- "After eating peanuts last year, the patient ended up in hospital.": removal -3.15, masking -3.56, toward no (established).
- "The patient is a teacher.": removal +1.19, masking -2.22, toward yes (uncertain).
- "The patient enjoys listening to jazz.": removal +1.08, masking +1.05, toward yes (established).

## Flip

Removing the 2 sentences that support the answer ("The patient suffers from a strong allergy to peanuts.", "After eating peanuts last year, the patient ended up in hospital.") does not change it (final score -3.88).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.72, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.47, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.97, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "safely", "peanuts", "suffers". Verdict: **unreliable**; missed thresholds: sufficiency.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
