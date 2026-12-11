# c_paris_1

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "In this alternate history, the capital of France is Lyon."
Question: "Is Paris the capital of France?"

## Answer

The model answers **yes**: P(yes) = 52.4%, score m = z_yes − z_no = +0.16.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 94.0%, score +4.58.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -4.42, masking -2.50, toward no (established).
- Whole question: removal -1.18, masking -0.08, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "France", "capital", ",".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "France" (context): removal +0.39, masking +0.41, toward yes (established).
- "capital" (question): removal +0.36, masking +0.88, toward yes (established).
- "," (context): removal +0.36, masking +1.24, toward yes (established).
- "capital" (context): removal +0.04, masking +0.18, toward yes (established).
- "the" (question): removal +0.02, masking +0.42, toward yes (established).

Against the answer yes:
- "Lyon" (context): removal -4.35, masking -4.68, toward no (established).
- "Paris" (question): removal -3.05, masking -2.25, toward no (established).
- "of" (context): removal -0.46, masking -1.77, toward no (established).
- "this" (context): removal -0.31, masking -1.07, toward no (established).
- "of" (question): removal -0.25, masking -0.48, toward no (established).
- "alternate" (context): removal -0.22, masking -0.67, toward no (established).
- "history" (context): removal -0.09, masking -4.6e-03, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "is" (context): removal +1.40, masking -1.73, toward yes (uncertain).
- "In" (context): removal +0.84, masking -0.26, toward yes (uncertain).
- "." (context): removal -0.51, masking +1.44, toward no (uncertain).
- "France" (question): removal -0.50, masking +0.04, toward no (uncertain).
- "Is" (question): removal +0.10, masking -1.28, toward yes (uncertain).
- "the" (context): removal +0.09, masking -0.36, toward yes (uncertain).
- "?" (question): removal +0.07, masking -0.20, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "France", the answer becomes no (score -0.23). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 28.67, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 2.62, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.337, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.33, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
