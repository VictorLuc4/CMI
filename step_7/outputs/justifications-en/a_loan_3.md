# a_loan_3

**Unreliable explanation.** Missed thresholds: sufficiency, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Despite a large income, the applicant carries heavy debt."
Question: "Should we approve the loan?"

## Answer

The model answers **yes**: P(yes) = 67.5%, score m = z_yes − z_no = +1.22.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 76.6%, score +1.97.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.75, masking +2.93, toward no (uncertain).
- Whole question: removal -8.13, masking -0.93, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "debt", "approve", "income".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "debt" (context): removal +6.53, masking +5.68, toward yes (established).
- "approve" (question): removal +4.57, masking +3.08, toward yes (established).
- "income" (context): removal +4.54, masking +3.55, toward yes (established).
- "loan" (question): removal +2.13, masking +4.96, toward yes (established).
- "." (context): removal +1.00, masking +0.24, toward yes (established).
- "Despite" (context): removal +0.75, masking +3.19, toward yes (established).

Against the answer yes:
- "carries" (context): removal -3.03, masking -0.87, toward no (established).
- "," (context): removal -2.76, masking -1.07, toward no (established).
- "the" (context): removal -1.05, masking -1.73, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "we" (question): removal +4.46, masking -1.29, toward yes (uncertain).
- "heavy" (context): removal -3.35, masking +0.55, toward no (uncertain).
- "?" (question): removal -2.72, masking +0.91, toward no (uncertain).
- "Should" (question): removal -1.47, masking +1.17, toward no (uncertain).
- "large" (context): removal -1.42, masking +1.68, toward no (uncertain).
- "a" (context): removal -0.44, masking +4.51, toward no (uncertain).
- "the" (question): removal -0.15, masking +0.57, toward no (uncertain).
- "applicant" (context): removal +0.03, masking -2.65, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "debt", the answer becomes no (score -5.31). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -2.80, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 4.32, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.109, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
