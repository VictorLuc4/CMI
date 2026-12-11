# login_b

Context: "{"user": "k-7", "login": "error"}"
Question: "Did the login succeed?"

## Answer

The model answers **no**: P(yes) = 0.5%, score m = z_yes − z_no = -8.71.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 82.2%, score +2.55.
The context therefore flips the answer.

- Whole context: removal -11.26, masking -11.04, toward no (established).
- Whole question: removal -3.75, masking -7.46, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "error" (context): removal -9.85, masking -8.64, toward no (established).
- "login" (context): removal -5.84, masking -4.92, toward no (established).
- "succeed" (question): removal -4.48, masking -6.41, toward no (established).
- "login" (question): removal -4.22, masking -4.18, toward no (established).
- "Did" (question): removal -3.75, masking -5.42, toward no (established).
- """ (context): removal -2.31, masking -1.27, toward no (established).
- "":" (context): removal -2.27, masking -11.76, toward no (established).
- """ (context): removal -1.91, masking -3.69, toward no (established).
- "}" (context): removal -1.65, masking -0.42, toward no (established).
- "?" (question): removal -0.15, masking -2.39, toward no (established).

Against the answer no:
- "k" (context): removal +5.19, masking +2.59, toward yes (established).
- ""," (context): removal +3.61, masking +4.73, toward yes (established).
- "user" (context): removal +1.87, masking +1.31, toward yes (established).
- "-" (context): removal +1.25, masking +1.74, toward yes (established).
- """ (context): removal +0.22, masking +2.21, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "{"" (context): removal +5.52, masking -0.73, toward yes (uncertain).
- "":" (context): removal -1.05, masking +2.41, toward no (uncertain).
- "the" (question): removal +0.73, masking -5.37, toward yes (uncertain).
- "7" (context): removal +0.56, masking -1.01, toward yes (uncertain).
- """ (context): removal +6.6e-03, masking -1.89, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "error", the answer becomes yes (score +1.14). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("error", "login", "succeed") moves the score back by +6.09 toward the other answer; the sum of their individual weights is +20.17.
Out of 100 removals of 3 randomly drawn words, 29 move the score back at least as much: p = 0.297.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
