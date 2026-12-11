# subscribed_a

Context: "{"user": "u-31", "subscribed": true}"
Question: "Is the user subscribed?"

## Answer

The model answers **yes**: P(yes) = 50.9%, score m = z_yes − z_no = +0.06.

## Role of the context

Without context, the model would answer **no**: P(yes) = 25.5%, score -1.79.
So the context flips the answer.

- Whole context: removal +1.85, masking +1.28, toward yes (established).
- Whole question: removal +4.60, masking +1.28, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "user" (question): removal +6.47, masking +0.06, toward yes (established).
- "subscribed" (question): removal +5.39, masking +3.32, toward yes (established).
- "?" (question): removal +5.29, masking +1.33, toward yes (established).
- "subscribed" (context): removal +1.65, masking +0.71, toward yes (established).

Against the answer yes:
- ""," (context): removal -3.85, masking -6.43, toward no (established).
- "31" (context): removal -3.31, masking -3.95, toward no (established).
- "":" (context): removal -2.63, masking -3.95, toward no (established).
- "-" (context): removal -2.50, masking -3.33, toward no (established).
- "the" (question): removal -1.57, masking -4.76, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "true" (context): removal +6.59, masking -1.62, toward yes (uncertain).
- """ (context): removal +5.02, masking -4.03, toward yes (uncertain).
- "{"" (context): removal -2.49, masking +2.59, toward no (uncertain).
- """ (context): removal +1.91, masking -1.26, toward yes (uncertain).
- "}" (context): removal +1.27, masking -2.60, toward yes (uncertain).
- "u" (context): removal +0.50, masking -2.59, toward yes (uncertain).
- "Is" (question): removal -0.50, masking +2.44, toward no (uncertain).
- "user" (context): removal +0.46, masking -1.18, toward yes (uncertain).
- "":" (context): removal +0.43, masking -3.88, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "user" makes the answer become no (score -6.41). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("user", "subscribed", "?") moves the score back by +4.81 toward the other answer; the sum of their individual weights is +17.15.
Out of 100 removals of 3 randomly drawn words, 15 move the score back at least as much: p = 0.158.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
