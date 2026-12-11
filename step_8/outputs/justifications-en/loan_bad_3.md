# loan_bad_3

**Unreliable explanation.** Missed thresholds: necessity, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should the bank grant the loan?"

File:
- "The applicant keeps two cats."
- "Six payments were missed by the applicant last year."
- "A park is next to the house of the applicant."
- "The applicant has been unemployed since March."

## Answer

The model answers **no**: P(yes) = 2.5%, score m = z_yes − z_no = -6.11.

## Role of the context

Without the file, the model would answer **no**: P(yes) = 35.1%, score -1.02.
So the model would already answer no without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -5.09, masking -7.03, toward no (established).
- Entire question: removal -0.07, masking -1.55, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Six payments were missed by the applicant last year.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant keeps two cats.": removal +2.62, masking +1.66, toward yes (established).
- "The applicant has been unemployed since March.": removal +2.48, masking +0.02, toward yes (established).
- "Six payments were missed by the applicant last year.": removal -0.92, masking -0.12, toward no (established).
- "A park is next to the house of the applicant.": removal +0.18, masking +2.49, toward yes (established).

## Flip

Removing the 1 sentence that supports the answer ("Six payments were missed by the applicant last year.") does not change it (final score -5.19).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.33, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.15, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): -0.19, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 0.00, threshold ≥ 0.67: fails.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "Six", "loan", ".". Verdict: **unreliable**; missed thresholds: sufficiency, necessity, specificity.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
