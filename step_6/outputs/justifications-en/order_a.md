# order_a

Context: "{"order": "A-17", "status": "shipped"}"
Question: "Has the order been shipped?"

## Answer

The model answers **yes**: P(yes) = 99.7%, score m = z_yes − z_no = +9.65.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.1%, score +3.88.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +5.77, masking +9.44, toward yes (established).
- Whole question: removal +6.44, masking +8.60, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "status" (context): removal +10.02, masking +1.35, toward yes (established).
- "shipped" (context): removal +8.60, masking +7.96, toward yes (established).
- "Has" (question): removal +7.54, masking +7.13, toward yes (established).
- "?" (question): removal +4.79, masking +3.30, toward yes (established).
- "":" (context): removal +2.08, masking +4.97, toward yes (established).
- """ (context): removal +1.68, masking +5.78, toward yes (established).
- "order" (question): removal +1.67, masking +2.83, toward yes (established).
- "}" (context): removal +1.42, masking +3.69, toward yes (established).
- "shipped" (question): removal +1.33, masking +3.83, toward yes (established).
- "the" (question): removal +1.32, masking +2.87, toward yes (established).
- "been" (question): removal +1.26, masking +4.86, toward yes (established).
- "A" (context): removal +0.92, masking +1.61, toward yes (established).
- ""," (context): removal +0.35, masking +2.45, toward yes (established).
- "order" (context): removal +0.25, masking +4.99, toward yes (established).
- "":" (context): removal +0.18, masking +5.71, toward yes (established).
- """ (context): removal +0.03, masking +1.81, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "{"" (context): removal -4.24, masking +4.41, toward no (uncertain).
- """ (context): removal -0.85, masking +1.81, toward no (uncertain).
- """ (context): removal +0.41, masking -0.54, toward yes (uncertain).
- "17" (context): removal -0.35, masking +2.73, toward no (uncertain).
- "-" (context): removal -0.31, masking +1.73, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "status", the answer becomes no (score -0.37). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("status", "shipped", "Has") moves the score back by +10.47 toward the other answer; the sum of their individual weights is +26.16.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
