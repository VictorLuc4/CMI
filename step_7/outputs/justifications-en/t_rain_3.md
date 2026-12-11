# t_rain_3

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Oslo is having a rainy day."
Question: "Is it raining in Oslo today?"

## Answer

The model answers **yes**: P(yes) = 99.3%, score m = z_yes − z_no = +8.32.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.7%, score +5.62.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.70, masking +4.67, toward yes (established).
- Whole question: removal +3.86, masking +5.43, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "rainy", "raining", "having".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "rainy" (context): removal +14.62, masking +11.57, toward yes (established).
- "raining" (question): removal +5.41, masking +4.53, toward yes (established).
- "having" (context): removal +3.01, masking +5.07, toward yes (established).
- "in" (question): removal +2.71, masking +2.30, toward yes (established).
- "Oslo" (question): removal +2.62, masking +3.17, toward yes (established).
- "today" (question): removal +0.92, masking +3.32, toward yes (established).
- "Is" (question): removal +0.66, masking +1.87, toward yes (established).
- "is" (context): removal +0.59, masking +1.84, toward yes (established).
- "day" (context): removal +0.30, masking +2.05, toward yes (established).
- "." (context): removal +0.21, masking +0.69, toward yes (established).
- "Oslo" (context): removal +0.16, masking +2.27, toward yes (established).
- "it" (question): removal +0.11, masking +2.42, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -0.90, masking +1.03, toward no (uncertain).
- "a" (context): removal -0.60, masking +5.99, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "rainy", the answer becomes no (score -6.30). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.15, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.71, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.396, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
