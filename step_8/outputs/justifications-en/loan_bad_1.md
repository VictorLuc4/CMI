# loan_bad_1

**Unreliable explanation.** Missed thresholds: sufficiency, necessity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should the loan be approved?"

File:
- "The applicant missed six payments last year."
- "The applicant has two cats."
- "The applicant lost their job in March."
- "The applicant lives near a park."

## Answer

The model answers **no**: P(yes) = 2.5%, score m = z_yes − z_no = -6.11.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
So the file flips the answer.

- Entire file: removal -7.07, masking -5.70, toward no (established).
- Entire question: removal +0.67, masking -3.20, toward yes (uncertain).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The applicant lost their job in March.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant has two cats.": removal +4.67, masking +2.48, toward yes (established).
- "The applicant missed six payments last year.": removal +3.81, masking +1.86, toward yes (established).
- "The applicant lives near a park.": removal +3.45, masking -0.11, toward yes (uncertain).
- "The applicant lost their job in March.": removal -2.43, masking -0.65, toward no (established).

## Flip

Removing the 1 sentence that supports the answer ("The applicant lost their job in March.") does not change it (final score -3.68).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -0.76, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.40, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): -1.42, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites ".", "?", "applicant". Verdict: **unreliable**; missed thresholds: stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
