# x_sarah_3

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Sarah's brother eats meat daily, but Sarah is vegetarian."
Question: "Does Sarah eat meat?"

## Answer

The model answers **yes**: P(yes) = 79.1%, score m = z_yes − z_no = +2.22.

## Role of the context

Without context, the model would answer **no**: P(yes) = 35.7%, score -0.98.
The context therefore flips the answer.

- Whole context: removal +3.20, masking -0.94, toward yes (uncertain).
- Whole question: removal +3.28, masking +4.56, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "Sarah's", "meat", "eat".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Sarah's" (context): removal +7.00, masking +1.76, toward yes (established).
- "meat" (question): removal +3.38, masking +2.29, toward yes (established).
- "eat" (question): removal +3.34, masking +3.16, toward yes (established).
- "Does" (question): removal +2.13, masking +1.55, toward yes (established).
- "?" (question): removal +1.06, masking +1.26, toward yes (established).

Against the answer yes:
- "brother" (context): removal -1.81, masking -3.59, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Sarah" (question): removal -3.57, masking +0.25, toward no (uncertain).
- "vegetarian" (context): removal +3.56, masking -1.20, toward yes (uncertain).
- "Sarah" (context): removal +2.92, masking -0.61, toward yes (uncertain).
- "meat" (context): removal +2.57, masking -0.07, toward yes (uncertain).
- "." (context): removal +2.29, masking -0.20, toward yes (uncertain).
- "but" (context): removal -1.06, masking +3.58, toward no (uncertain).
- "is" (context): removal -0.97, masking +2.30, toward no (uncertain).
- "eats" (context): removal -0.69, masking +0.04, toward no (uncertain).
- "," (context): removal +0.56, masking -2.74, toward yes (uncertain).
- "daily" (context): removal +0.17, masking -1.16, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Sarah's", the answer becomes no (score -4.78). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -1.32, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 2.15, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.218, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
