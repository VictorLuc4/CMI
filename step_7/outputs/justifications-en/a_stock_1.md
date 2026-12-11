# a_stock_1

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "{"company": "Nova", "revenue_growth_pct": 5, "debt": "medium"}"
Question: "Is Nova a good investment?"

## Answer

The model answers **yes**: P(yes) = 59.7%, score m = z_yes − z_no = +0.65.

## Role of the context

Without context, the model would answer **no**: P(yes) = 31.2%, score -1.32.
The context therefore flips the answer.

- Whole context: removal +1.97, masking +0.83, toward yes (established).
- Whole question: removal +1.27, masking +2.79, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "good", "":", "debt".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "good" (question): removal +1.40, masking +1.61, toward yes (established).
- "":" (context): removal +0.56, masking +0.48, toward yes (established).
- "debt" (context): removal +0.42, masking +0.85, toward yes (established).
- """ (context): removal +0.18, masking +0.30, toward yes (established).

Against the answer yes:
- "{"" (context): removal -0.76, masking -1.83, toward no (established).
- "}" (context): removal -0.68, masking -0.35, toward no (established).
- """ (context): removal -0.60, masking -0.59, toward no (established).
- "revenue_growth_pct" (context): removal -0.53, masking -0.10, toward no (established).
- "company" (context): removal -0.52, masking -1.04, toward no (established).
- "," (context): removal -0.10, masking -0.18, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "a" (question): removal -1.14, masking +1.42, toward no (uncertain).
- "investment" (question): removal +1.10, masking -1.34, toward yes (uncertain).
- "Nova" (question): removal -0.73, masking +0.53, toward no (uncertain).
- "Is" (question): removal -0.72, masking +2.70, toward no (uncertain).
- "?" (question): removal +0.52, masking -0.21, toward yes (uncertain).
- "5" (context): removal -0.51, masking +0.52, toward no (uncertain).
- ""," (context): removal -0.46, masking +0.08, toward no (uncertain).
- "":" (context): removal +0.44, masking -0.52, toward yes (uncertain).
- "Nova" (context): removal +0.30, masking -0.51, toward yes (uncertain).
- """ (context): removal -0.24, masking +0.03, toward no (uncertain).
- "medium" (context): removal -0.22, masking +0.84, toward no (uncertain).
- """ (context): removal +0.17, masking -0.18, toward yes (uncertain).
- "":" (context): removal -0.17, masking +0.22, toward no (uncertain).
- """ (context): removal +0.12, masking -0.16, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "good", the answer becomes no (score -0.75). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -5.02, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 4.41, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.059, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
