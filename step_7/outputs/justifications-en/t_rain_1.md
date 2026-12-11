# t_rain_1

**Unreliable explanation.** Missed thresholds: necessity, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "It is raining in Oslo."
Question: "Is it raining in Oslo?"

## Answer

The model answers **yes**: P(yes) = 99.3%, score m = z_yes − z_no = +8.20.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.9%, score +4.06.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.14, masking +6.48, toward yes (established).
- Whole question: removal +1.42, masking +6.38, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "raining", "in", "raining".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "raining" (context): removal +9.55, masking +9.72, toward yes (established).
- "in" (question): removal +4.34, masking +3.28, toward yes (established).
- "raining" (question): removal +2.00, masking +2.42, toward yes (established).
- "Oslo" (context): removal +1.91, masking +2.13, toward yes (established).
- "It" (context): removal +1.88, masking +0.82, toward yes (established).
- "Oslo" (question): removal +1.11, masking +4.14, toward yes (established).
- "is" (context): removal +0.11, masking +2.81, toward yes (established).
- "Is" (question): removal +0.06, masking +0.29, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "it" (question): removal -0.91, masking +1.10, toward no (uncertain).
- "." (context): removal -0.76, masking +2.17, toward no (uncertain).
- "?" (question): removal -0.25, masking +2.80, toward no (uncertain).
- "in" (context): removal -0.01, masking +1.61, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "raining", the answer becomes no (score -1.35). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.30, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.31, threshold ≥ 0.50: fails.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.574, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
