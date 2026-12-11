# loan_good_2

**Unreliable explanation.** Missed thresholds: specificity, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should we approve the loan?"

File:
- "Every past payment of the applicant was made on time."
- "Gardening is a hobby of the applicant."
- "The applicant has worked in the same secure job for a decade."
- "The applicant rides a red bicycle."

## Answer

The model answers **no**: P(yes) = 2.6%, score m = z_yes − z_no = -6.02.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 76.6%, score +1.97.
So the file flips the answer.

- Entire file: removal -7.99, masking -5.90, toward no (established).
- Entire question: removal -3.03, masking -3.99, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The applicant rides a red bicycle.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant rides a red bicycle.": removal -3.37, masking -1.21, toward no (established).
- "The applicant has worked in the same secure job for a decade.": removal +3.17, masking +3.50, toward yes (established).
- "Gardening is a hobby of the applicant.": removal -2.93, masking -0.19, toward no (established).
- "Every past payment of the applicant was made on time.": removal +0.31, masking +2.50, toward yes (established).

## Flip

Removing, from heaviest to lightest, "The applicant rides a red bicycle.", "Gardening is a hobby of the applicant." makes the answer become yes (score +3.82).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.80, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.56, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.87, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 0.00, threshold ≥ 0.67: fails.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "time", "?", ".". Verdict: **unreliable**; missed thresholds: stability, prediction.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
