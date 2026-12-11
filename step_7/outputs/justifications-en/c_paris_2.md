# c_paris_2

**Unreliable explanation.** Missed thresholds: specificity, stability, prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "This alternate history makes Lyon the capital of France."
Question: "Is Paris the capital of France?"

## Answer

The model answers **no**: P(yes) = 40.2%, score m = z_yes − z_no = -0.66.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 94.0%, score +4.58.
The context therefore flips the answer.

- Whole context: removal -5.24, masking -3.52, toward no (established).
- Whole question: removal -2.64, masking -1.47, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "makes", "Lyon", "Paris".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "makes" (context): removal -4.55, masking -2.18, toward no (established).
- "Lyon" (context): removal -4.04, masking -3.69, toward no (established).
- "Paris" (question): removal -3.65, masking -3.64, toward no (established).
- "history" (context): removal -1.60, masking -1.27, toward no (established).
- "of" (context): removal -1.24, masking -1.03, toward no (established).

Against the answer no:
- "the" (question): removal +3.34, masking +3.86, toward yes (established).
- "capital" (question): removal +2.19, masking +2.19, toward yes (established).
- "capital" (context): removal +1.32, masking +0.19, toward yes (established).
- "Is" (question): removal +0.85, masking +3.08, toward yes (established).
- "the" (context): removal +0.69, masking +6.77, toward yes (established).
- "France" (context): removal +0.17, masking +2.79, toward yes (established).
- "?" (question): removal +0.13, masking +0.29, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal +3.25, masking -0.41, toward yes (uncertain).
- "of" (question): removal -0.73, masking +0.50, toward no (uncertain).
- "This" (context): removal +0.69, masking -0.69, toward yes (uncertain).
- "alternate" (context): removal +0.64, masking -0.42, toward yes (uncertain).
- "France" (question): removal -0.31, masking +1.20, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "makes", the answer becomes yes (score +3.89). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 7.67, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 4.80, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.238, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.33, threshold ≥ 0.67: fails.
  Stability not measurable: no other paraphrase gives the same answer.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
