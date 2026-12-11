# x_sarah_2

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Sarah never eats meat, unlike her brother who eats it daily."
Question: "Does Sarah eat meat?"

## Answer

The model answers **no**: P(yes) = 34.8%, score m = z_yes − z_no = -1.05.

## Role of the context

Without context, the model would answer **no**: P(yes) = 35.7%, score -0.98.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.07, masking -4.10, toward no (established).
- Whole question: removal -3.82, masking -1.39, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "never", "meat", "her".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "never" (context): removal -5.62, masking -7.29, toward no (established).
- "meat" (question): removal -0.67, masking -0.19, toward no (established).
- "her" (context): removal -0.56, masking -1.26, toward no (established).
- "it" (context): removal -0.37, masking -1.02, toward no (established).

Against the answer no:
- "Does" (question): removal +3.09, masking +2.54, toward yes (established).
- "unlike" (context): removal +0.35, masking +0.36, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Sarah" (question): removal -4.67, masking +1.08, toward no (uncertain).
- "meat" (context): removal +2.62, masking -0.38, toward yes (uncertain).
- "Sarah" (context): removal -1.39, masking +0.60, toward no (uncertain).
- "brother" (context): removal +0.85, masking -0.47, toward yes (uncertain).
- "eats" (context): removal -0.69, masking +0.57, toward no (uncertain).
- "daily" (context): removal +0.64, masking -2.09, toward yes (uncertain).
- "who" (context): removal +0.63, masking -1.10, toward yes (uncertain).
- "?" (question): removal -0.58, masking +4.05, toward no (uncertain).
- "eat" (question): removal -0.38, masking +0.21, toward no (uncertain).
- "," (context): removal -0.11, masking +3.30, toward no (uncertain).
- "." (context): removal +0.11, masking -1.24, toward yes (uncertain).
- "eats" (context): removal +0.06, masking -0.51, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "never", the answer becomes yes (score +4.57). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 2.64, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 4.37, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.149, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
