# q_invest_json_good

Context: "{"company": "Acme", "revenue_growth_pct": 35, "debt": "low"}"
Question: "Is Acme a good investment?"

## Answer

The model answers **yes**: P(yes) = 57.8%, score m = z_yes − z_no = +0.53.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 51.6%, score +0.11.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.42, masking +0.41, toward yes (established).
- Whole question: removal -0.13, masking +2.67, toward no (uncertain).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "debt" (context): removal +2.53, masking +3.59, toward yes (established).
- "low" (context): removal +1.74, masking +1.30, toward yes (established).
- "Acme" (context): removal +0.67, masking +0.10, toward yes (established).
- """ (context): removal +0.66, masking +1.78, toward yes (established).
- "good" (question): removal +0.53, masking +2.69, toward yes (established).
- "Is" (question): removal +0.18, masking +0.71, toward yes (established).
- """ (context): removal +0.01, masking +2.31, toward yes (established).

Against the answer yes:
- "investment" (question): removal -1.45, masking -1.26, toward no (established).
- "a" (question): removal -1.01, masking -0.31, toward no (established).
- "Acme" (question): removal -0.98, masking -0.05, toward no (established).
- "revenue_growth_pct" (context): removal -0.95, masking -1.20, toward no (established).
- "{"" (context): removal -0.92, masking -1.52, toward no (established).
- "35" (context): removal -0.90, masking -0.84, toward no (established).
- "":" (context): removal -0.83, masking -1.32, toward no (established).
- """ (context): removal -0.83, masking -2.73, toward no (established).
- "?" (question): removal -0.65, masking -5.4e-03, toward no (established).
- "":" (context): removal -0.59, masking -0.09, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "company" (context): removal -1.64, masking +0.50, toward no (uncertain).
- """ (context): removal +0.37, masking -0.03, toward yes (uncertain).
- "," (context): removal +0.33, masking -0.58, toward yes (uncertain).
- "":" (context): removal +0.31, masking -0.05, toward yes (uncertain).
- ""," (context): removal +0.21, masking -0.26, toward yes (uncertain).
- "}" (context): removal -0.09, masking +0.27, toward no (uncertain).
- """ (context): removal +0.06, masking -0.32, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "debt", the answer becomes no (score -2.00). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("debt", "low", "Acme") moves the score back by +2.16 toward the other answer; the sum of their individual weights is +4.94.
Out of 100 removals of 3 randomly drawn words, 15 move the score back at least as much: p = 0.158.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
