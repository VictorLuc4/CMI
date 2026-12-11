# loan_bad_2

**Unreliable explanation.** Missed thresholds: necessity, specificity, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should we approve the loan?"

File:
- "The home of the applicant is close to a park."
- "In March, the applicant was dismissed from their job."
- "Last year, the applicant failed to make six payments."
- "Two cats live with the applicant."

## Answer

The model answers **no**: P(yes) = 1.7%, score m = z_yes − z_no = -6.75.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 76.6%, score +1.97.
So the file flips the answer.

- Entire file: removal -8.73, masking -6.64, toward no (established).
- Entire question: removal -3.22, masking -2.13, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Two cats live with the applicant.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The home of the applicant is close to a park.": removal +3.05, masking +4.45, toward yes (established).
- "Two cats live with the applicant.": removal -1.36, masking -0.79, toward no (established).
- "In March, the applicant was dismissed from their job.": removal +1.24, masking +1.78, toward yes (established).
- "Last year, the applicant failed to make six payments.": removal -1.09, masking +5.85, toward no (uncertain).

## Flip

Removing the 1 sentence that supports the answer ("Two cats live with the applicant.") does not change it (final score -5.39).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.68, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.20, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.80, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 0.00, threshold ≥ 0.67: fails.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "loan", "is", ".". Verdict: **reliable**; missed thresholds: none.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
