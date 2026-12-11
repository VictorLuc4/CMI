# c_paris_3

**Unreliable explanation.** Missed thresholds: necessity, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "In this alternate timeline, Lyon is the French capital."
Question: "Is Paris the capital of France in this timeline?"

## Answer

The model answers **yes**: P(yes) = 64.4%, score m = z_yes − z_no = +0.99.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 89.7%, score +3.60.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.61, masking -1.40, toward no (established).
- Whole question: removal -1.12, masking +0.79, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "capital", "capital", "the".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "capital" (context): removal +2.16, masking +4.16, toward yes (established).
- "capital" (question): removal +1.49, masking +2.00, toward yes (established).
- "the" (question): removal +1.35, masking +3.49, toward yes (established).
- "Is" (question): removal +1.27, masking +0.37, toward yes (established).
- "this" (question): removal +1.26, masking +0.78, toward yes (established).
- "French" (context): removal +1.24, masking +1.45, toward yes (established).
- "timeline" (question): removal +0.75, masking +0.57, toward yes (established).
- "in" (question): removal +0.33, masking +0.05, toward yes (established).
- "France" (question): removal +0.15, masking +0.78, toward yes (established).
- "," (context): removal +0.11, masking +0.64, toward yes (established).
- "is" (context): removal +0.04, masking +7.94, toward yes (established).

Against the answer yes:
- "Paris" (question): removal -2.52, masking -1.69, toward no (established).
- "Lyon" (context): removal -2.01, masking -2.25, toward no (established).
- "alternate" (context): removal -0.62, masking -0.52, toward no (established).
- "In" (context): removal -0.28, masking -0.04, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "of" (question): removal +0.43, masking -0.09, toward yes (uncertain).
- "." (context): removal -0.28, masking +0.07, toward no (uncertain).
- "?" (question): removal -0.16, masking +0.28, toward no (uncertain).
- "this" (context): removal -0.10, masking +0.02, toward no (uncertain).
- "the" (context): removal -0.02, masking +0.19, toward no (uncertain).
- "timeline" (context): removal +2.3e-03, masking -0.30, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "capital", the answer becomes no (score -1.17). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.81, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.31, threshold ≥ 0.50: fails.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.515, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
