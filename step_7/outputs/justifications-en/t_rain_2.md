# t_rain_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Rain is falling in Oslo right now."
Question: "Is it raining in Oslo?"

## Answer

The model answers **yes**: P(yes) = 99.4%, score m = z_yes − z_no = +8.63.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.9%, score +4.06.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.57, masking +7.08, toward yes (established).
- Whole question: removal +1.95, masking +7.68, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "Rain", "in", "Is".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Rain" (context): removal +3.78, masking +3.87, toward yes (established).
- "in" (question): removal +3.26, masking +2.52, toward yes (established).
- "Is" (question): removal +2.08, masking +1.75, toward yes (established).
- "Oslo" (context): removal +1.69, masking +2.04, toward yes (established).
- "Oslo" (question): removal +0.63, masking +2.40, toward yes (established).
- "raining" (question): removal +0.27, masking +3.15, toward yes (established).
- "is" (context): removal +0.24, masking +1.50, toward yes (established).
- "in" (context): removal +0.18, masking +0.70, toward yes (established).
- "it" (question): removal +0.15, masking +2.81, toward yes (established).

Against the answer yes:
- "right" (context): removal -0.37, masking -0.27, toward no (established).
- "." (context): removal -0.06, masking -1.35, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -0.43, masking +2.85, toward no (uncertain).
- "falling" (context): removal -0.36, masking +1.32, toward no (uncertain).
- "now" (context): removal +0.15, masking -1.21, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Rain", "in", "Is", "Oslo", "Oslo", "raining", the answer becomes no (score -2.70). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.05, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.58, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.149, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.25, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
