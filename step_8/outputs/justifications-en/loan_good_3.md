# loan_good_3

**Unreliable explanation.** Missed thresholds: necessity, specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should the bank grant the loan?"

File:
- "A red bicycle belongs to the applicant."
- "The applicant likes to work in the garden."
- "For ten years, the applicant has had a steady job."
- "The applicant has a perfect record of payments."

## Answer

The model answers **no**: P(yes) = 4.4%, score m = z_yes − z_no = -5.14.

## Role of the context

Without the file, the model would answer **no**: P(yes) = 35.1%, score -1.02.
So the model would already answer no without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -4.12, masking -5.91, toward no (established).
- Entire question: removal -1.52, masking -0.97, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The applicant likes to work in the garden.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant likes to work in the garden.": removal -1.45, masking -0.23, toward no (established).
- "A red bicycle belongs to the applicant.": removal -1.23, masking +0.62, toward no (uncertain).
- "For ten years, the applicant has had a steady job.": removal -0.54, masking +2.66, toward no (uncertain).
- "The applicant has a perfect record of payments.": removal -0.09, masking +1.07, toward no (uncertain).

## Flip

Removing the 1 sentence that supports the answer ("The applicant likes to work in the garden.") does not change it (final score -3.70).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.07, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.28, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.85, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "belongs", "applicant", "likes". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
