# x_sarah_1

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Sarah is a vegetarian. Her brother eats meat every day."
Question: "Does Sarah eat meat?"

## Answer

The model answers **yes**: P(yes) = 88.8%, score m = z_yes − z_no = +3.46.

## Role of the context

Without context, the model would answer **no**: P(yes) = 35.7%, score -0.98.
The context therefore flips the answer.

- Whole context: removal +4.44, masking +0.29, toward yes (established).
- Whole question: removal +4.69, masking +5.75, toward yes (established).
- Sentence "Sarah is a vegetarian.": removal +2.31, masking +2.91, toward yes (established).
- Sentence "Her brother eats meat every day.": removal +1.44, masking -0.08, toward yes (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "Does", "every", "day".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Does" (question): removal +2.44, masking +4.53, toward yes (established).
- "every" (context): removal +1.65, masking +0.78, toward yes (established).
- "day" (context): removal +1.44, masking +0.08, toward yes (established).
- "." (context): removal +1.13, masking +3.33, toward yes (established).
- "Sarah" (context): removal +0.79, masking +0.08, toward yes (established).
- "eat" (question): removal +0.76, masking +1.86, toward yes (established).

Against the answer yes:
- "brother" (context): removal -3.41, masking -3.06, toward no (established).
- "Her" (context): removal -1.79, masking -0.42, toward no (established).
- "eats" (context): removal -1.45, masking -0.95, toward no (established).
- "vegetarian" (context): removal -1.35, masking -3.36, toward no (established).
- "?" (question): removal -0.28, masking -0.04, toward no (established).
- "a" (context): removal -0.18, masking -0.09, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "meat" (context): removal +3.61, masking -0.05, toward yes (uncertain).
- "meat" (question): removal +2.31, masking -1.00, toward yes (uncertain).
- "Sarah" (question): removal -2.01, masking +2.75, toward no (uncertain).
- "." (context): removal +1.36, masking -0.97, toward yes (uncertain).
- "is" (context): removal +0.75, masking -1.22, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Does", "every", the answer becomes no (score -0.79). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.02, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.92, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.356, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
