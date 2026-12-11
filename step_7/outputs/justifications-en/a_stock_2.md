# a_stock_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "{"name": "Nova", "growth_pct": 5, "debt_level": "medium"}"
Question: "Is Nova a good investment?"

## Answer

The model answers **yes**: P(yes) = 73.0%, score m = z_yes − z_no = +1.65.

## Role of the context

Without context, the model would answer **no**: P(yes) = 31.2%, score -1.32.
The context therefore flips the answer.

- Whole context: removal +2.97, masking +1.87, toward yes (established).
- Whole question: removal +1.48, masking +2.89, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "Nova", "growth_pct", "Is".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Nova" (context): removal +1.32, masking +0.84, toward yes (established).
- "growth_pct" (context): removal +1.24, masking +1.47, toward yes (established).
- "Is" (question): removal +1.24, masking +2.80, toward yes (established).
- "debt_level" (context): removal +0.56, masking +1.52, toward yes (established).
- "medium" (context): removal +0.47, masking +1.60, toward yes (established).
- "good" (question): removal +0.43, masking +0.62, toward yes (established).
- """ (context): removal +0.13, masking +2.26, toward yes (established).
- "":" (context): removal +0.09, masking +0.20, toward yes (established).
- "," (context): removal +0.03, masking +0.70, toward yes (established).
- "":" (context): removal +0.02, masking +0.19, toward yes (established).
- """ (context): removal +0.01, masking +0.29, toward yes (established).

Against the answer yes:
- "investment" (question): removal -0.23, masking -0.25, toward no (established).
- """ (context): removal -0.09, masking -0.49, toward no (established).
- ""," (context): removal -0.03, masking -0.19, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal +1.05, masking -0.51, toward yes (uncertain).
- "Nova" (question): removal -0.67, masking +0.44, toward no (uncertain).
- """ (context): removal -0.44, masking +0.28, toward no (uncertain).
- "":" (context): removal +0.39, masking -1.07, toward yes (uncertain).
- "}" (context): removal -0.33, masking +0.98, toward no (uncertain).
- "{"" (context): removal +0.15, masking -0.81, toward yes (uncertain).
- "5" (context): removal -0.10, masking +1.08, toward no (uncertain).
- "a" (question): removal -0.06, masking +2.24, toward no (uncertain).
- "name" (context): removal +0.05, masking -0.72, toward yes (uncertain).
- """ (context): removal -0.03, masking +0.85, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Nova", "growth_pct", the answer becomes no (score -1.26). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.41, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.79, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.158, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
