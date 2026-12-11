# med_allergy_1

**Unreliable explanation.** Missed thresholds: necessity, specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Can the patient safely eat peanuts?"

File:
- "The patient likes jazz music."
- "The patient has a severe peanut allergy."
- "The patient works as a teacher."
- "The patient was hospitalised after eating peanuts last year."

## Answer

The model answers **no**: P(yes) = 12.8%, score m = z_yes − z_no = -3.19.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 69.8%, score +1.39.
The file therefore flips the answer.

- Whole file: removal -4.59, masking -2.11, toward no (established).
- Whole question: removal +3.45, masking +2.16, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The patient was hospitalised after eating peanuts last year.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient likes jazz music.": removal +5.42, masking +2.43, toward yes (established).
- "The patient has a severe peanut allergy.": removal -2.53, masking +1.85, toward no (uncertain).
- "The patient works as a teacher.": removal +2.14, masking +2.19, toward yes (established).
- "The patient was hospitalised after eating peanuts last year.": removal -0.78, masking -4.07, toward no (established).

## Flip

Removing the 1 sentences that support the answer ("The patient was hospitalised after eating peanuts last year.") does not change it (final score -2.41).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 3.24, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.24, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 3.25, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "safely", "peanuts", "severe". Verdict: **reliable**; missed thresholds: none.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
