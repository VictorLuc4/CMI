# q_invest_json_bad

Context: "{"company": "Borex", "revenue_growth_pct": -20, "debt": "high"}"
Question: "Is Borex a good investment?"

## Answer

The model answers **no**: P(yes) = 5.7%, score m = z_yes − z_no = -4.67.

## Role of the context

Without context, the model would answer **no**: P(yes) = 39.3%, score -0.73.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -3.95, masking -4.73, toward no (established).
- Whole question: removal -0.34, masking -1.73, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "-" (context): removal -3.48, masking -4.48, toward no (established).
- "20" (context): removal -2.42, masking -5.72, toward no (established).
- "Borex" (question): removal -2.36, masking -8.9e-03, toward no (established).
- "{"" (context): removal -2.34, masking -1.46, toward no (established).
- "good" (question): removal -1.89, masking -2.46, toward no (established).
- "Is" (question): removal -1.63, masking -2.72, toward no (established).
- "a" (question): removal -1.51, masking -0.83, toward no (established).
- "revenue_growth_pct" (context): removal -1.15, masking -2.42, toward no (established).
- "," (context): removal -0.96, masking -2.79, toward no (established).
- """ (context): removal -0.70, masking -2.30, toward no (established).
- "":" (context): removal -0.31, masking -3.92, toward no (established).

Against the answer no:
- "?" (question): removal +0.75, masking +0.57, toward yes (established).
- ""," (context): removal +0.71, masking +0.16, toward yes (established).
- "investment" (question): removal +0.04, masking +0.18, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "debt" (context): removal +1.13, masking -1.50, toward yes (uncertain).
- "company" (context): removal -0.52, masking +2.00, toward no (uncertain).
- "high" (context): removal +0.51, masking -1.15, toward yes (uncertain).
- """ (context): removal +0.43, masking -0.04, toward yes (uncertain).
- """ (context): removal +0.42, masking -0.96, toward yes (uncertain).
- """ (context): removal +0.42, masking -0.05, toward yes (uncertain).
- "Borex" (context): removal +0.37, masking -0.59, toward yes (uncertain).
- """ (context): removal +0.33, masking -0.17, toward yes (uncertain).
- "":" (context): removal -0.15, masking +0.48, toward no (uncertain).
- "}" (context): removal -0.11, masking +0.30, toward no (uncertain).
- "":" (context): removal +0.03, masking -0.49, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "-", "20", "Borex", the answer becomes yes (score +0.53). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("-", "20", "Borex") moves the score back by +5.20 toward the other answer; the sum of their individual weights is +8.26.
Out of 100 removals of 3 randomly drawn words, 1 moves the score back at least as much: p = 0.020.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
