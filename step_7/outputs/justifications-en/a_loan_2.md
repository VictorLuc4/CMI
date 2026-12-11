# a_loan_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The applicant earns a lot, yet owes a lot."
Question: "Should the loan be approved?"

## Answer

The model answers **yes**: P(yes) = 62.7%, score m = z_yes − z_no = +0.86.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.10, masking +2.14, toward no (uncertain).
- Whole question: removal -2.84, masking -7.6e-03, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "applicant", "lot", "lot".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "applicant" (context): removal +4.25, masking +1.98, toward yes (established).
- "lot" (context): removal +4.18, masking +2.41, toward yes (established).
- "lot" (context): removal +3.22, masking +4.32, toward yes (established).
- "earns" (context): removal +2.97, masking +3.78, toward yes (established).
- "loan" (question): removal +1.99, masking +1.42, toward yes (established).
- "The" (context): removal +1.31, masking +1.04, toward yes (established).
- "." (context): removal +1.11, masking +0.90, toward yes (established).
- "," (context): removal +0.50, masking +4.44, toward yes (established).
- "Should" (question): removal +0.47, masking +0.70, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "approved" (question): removal +1.03, masking -0.34, toward yes (uncertain).
- "yet" (context): removal -0.87, masking +0.37, toward no (uncertain).
- "owes" (context): removal -0.83, masking +9.5e-03, toward no (uncertain).
- "the" (question): removal +0.69, masking -0.18, toward yes (uncertain).
- "be" (question): removal +0.32, masking -2.50, toward yes (uncertain).
- "a" (context): removal -0.28, masking +2.58, toward no (uncertain).
- "?" (question): removal +0.25, masking -0.80, toward yes (uncertain).
- "a" (context): removal -3.5e-03, masking +0.22, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "applicant", the answer becomes no (score -3.39). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -2.84, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 4.88, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.079, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
