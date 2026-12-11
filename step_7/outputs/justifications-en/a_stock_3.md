# a_stock_3

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "{"debt": "medium", "company": "Nova", "revenue_growth_pct": 5}"
Question: "Should we invest in Nova?"

## Answer

The model answers **yes**: P(yes) = 81.8%, score m = z_yes − z_no = +2.51.

## Role of the context

Without context, the model would answer **no**: P(yes) = 7.7%, score -4.14.
The context therefore flips the answer.

- Whole context: removal +6.65, masking +3.21, toward yes (established).
- Whole question: removal +4.20, masking +5.52, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "invest", "5", "we".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "invest" (question): removal +3.64, masking +5.08, toward yes (established).
- "5" (context): removal +1.91, masking +0.18, toward yes (established).
- "we" (question): removal +1.77, masking +1.32, toward yes (established).
- "Nova" (context): removal +1.75, masking +1.06, toward yes (established).
- "Should" (question): removal +1.55, masking +0.97, toward yes (established).
- "Nova" (question): removal +1.29, masking +1.92, toward yes (established).
- "":" (context): removal +1.13, masking +1.13, toward yes (established).
- "{"" (context): removal +0.76, masking +1.03, toward yes (established).
- "revenue_growth_pct" (context): removal +0.35, masking +2.95, toward yes (established).
- "":" (context): removal +0.32, masking +0.52, toward yes (established).
- ""," (context): removal +0.25, masking +0.49, toward yes (established).
- "debt" (context): removal +0.05, masking +0.65, toward yes (established).
- """ (context): removal +0.03, masking +0.90, toward yes (established).
- "":" (context): removal +0.03, masking +0.15, toward yes (established).
- "in" (question): removal +0.02, masking +2.38, toward yes (established).

Against the answer yes:
- ""," (context): removal -1.55, masking -0.59, toward no (established).
- """ (context): removal -0.41, masking -0.21, toward no (established).
- "}" (context): removal -0.12, masking -0.07, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- """ (context): removal +0.90, masking -0.04, toward yes (uncertain).
- "company" (context): removal +0.82, masking -2.67, toward yes (uncertain).
- "medium" (context): removal +0.65, masking -0.35, toward yes (uncertain).
- "?" (question): removal -0.04, masking +5.33, toward no (uncertain).
- """ (context): removal +0.02, masking -0.82, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "invest", the answer becomes no (score -1.13). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.02, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.47, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.228, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
