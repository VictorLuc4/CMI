# charging_b

Context: "{"device": "phone", "charging": false}"
Question: "Is the phone charging?"

## Answer

The model answers **no**: P(yes) = 7.9%, score m = z_yes − z_no = -4.09.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 76.7%, score +1.98.
The context therefore flips the answer.

- Whole context: removal -6.07, masking -2.47, toward no (established).
- Whole question: removal -6.58, masking -4.12, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "false" (context): removal -6.78, masking -8.68, toward no (established).
- "the" (question): removal -3.95, masking -2.13, toward no (established).
- "charging" (question): removal -3.74, masking -4.78, toward no (established).
- "Is" (question): removal -2.80, masking -6.43, toward no (established).
- "?" (question): removal -2.42, masking -2.23, toward no (established).
- "":" (context): removal -2.19, masking -1.55, toward no (established).
- "}" (context): removal -1.87, masking -6.69, toward no (established).
- "charging" (context): removal -1.79, masking -2.46, toward no (established).
- """ (context): removal -1.67, masking -5.01, toward no (established).
- "phone" (context): removal -1.45, masking -0.40, toward no (established).
- """ (context): removal -0.98, masking -2.26, toward no (established).
- "{"" (context): removal -0.64, masking -2.77, toward no (established).
- ""," (context): removal -0.27, masking -3.00, toward no (established).

Against the answer no:
- "device" (context): removal +1.70, masking +1.73, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "":" (context): removal +1.03, masking -7.15, toward yes (uncertain).
- "phone" (question): removal -0.99, masking +1.69, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "false", the answer becomes yes (score +2.70). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("false", "the", "charging") moves the score back by +5.08 toward the other answer; the sum of their individual weights is +14.48.
Out of 100 removals of 3 randomly drawn words, 33 move the score back at least as much: p = 0.337.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
