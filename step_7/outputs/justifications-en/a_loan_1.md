# a_loan_1

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The applicant has a high income but also a lot of debt."
Question: "Should the loan be approved?"

## Answer

The model answers **yes**: P(yes) = 67.4%, score m = z_yes − z_no = +1.21.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.25, masking +2.49, toward yes (established).
- Whole question: removal -2.78, masking +0.07, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "high", "debt", "income".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "high" (context): removal +2.83, masking +2.59, toward yes (established).
- "debt" (context): removal +2.13, masking +2.79, toward yes (established).
- "income" (context): removal +2.05, masking +4.29, toward yes (established).
- "approved" (question): removal +1.96, masking +1.45, toward yes (established).
- "Should" (question): removal +1.78, masking +2.05, toward yes (established).
- "but" (context): removal +1.70, masking +3.53, toward yes (established).
- "also" (context): removal +1.65, masking +3.97, toward yes (established).
- "has" (context): removal +1.64, masking +3.65, toward yes (established).
- "." (context): removal +1.43, masking +2.99, toward yes (established).
- "applicant" (context): removal +1.03, masking +1.20, toward yes (established).
- "of" (context): removal +0.96, masking +2.47, toward yes (established).
- "a" (context): removal +0.58, masking +1.36, toward yes (established).
- "The" (context): removal +0.08, masking +3.99, toward yes (established).

Against the answer yes:
- "loan" (question): removal -1.05, masking -0.72, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "be" (question): removal +1.32, masking -0.56, toward yes (uncertain).
- "?" (question): removal +1.22, masking -0.05, toward yes (uncertain).
- "lot" (context): removal -0.56, masking +2.27, toward no (uncertain).
- "a" (context): removal -0.46, masking +0.82, toward no (uncertain).
- "the" (question): removal -0.30, masking +1.56, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "high", the answer becomes no (score -1.63). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 3.15, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 2.66, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.158, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
