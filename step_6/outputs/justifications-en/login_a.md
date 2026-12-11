# login_a

Context: "{"user": "k-7", "login": "ok"}"
Question: "Did the login succeed?"

## Answer

The model answers **yes**: P(yes) = 93.2%, score m = z_yes − z_no = +4.35.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 82.2%, score +2.55.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +1.80, masking +2.02, toward yes (established).
- Whole question: removal +9.09, masking +5.42, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "login" (question): removal +5.07, masking +3.52, toward yes (established).
- "k" (context): removal +4.95, masking +1.39, toward yes (established).
- "ok" (context): removal +3.21, masking +4.43, toward yes (established).
- "-" (context): removal +2.53, masking +3.41, toward yes (established).
- "}" (context): removal +2.49, masking +2.42, toward yes (established).
- "the" (question): removal +1.77, masking +1.05, toward yes (established).
- "Did" (question): removal +1.68, masking +0.83, toward yes (established).
- "{"" (context): removal +1.21, masking +2.57, toward yes (established).
- "succeed" (question): removal +1.11, masking +3.36, toward yes (established).
- """ (context): removal +1.06, masking +0.76, toward yes (established).
- "?" (question): removal +0.58, masking +0.50, toward yes (established).
- """ (context): removal +0.32, masking +5.36, toward yes (established).
- """ (context): removal +0.22, masking +1.29, toward yes (established).

Against the answer yes:
- "":" (context): removal -3.20, masking -1.57, toward no (established).
- ""," (context): removal -0.66, masking -0.60, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- """ (context): removal -4.05, masking +2.39, toward no (uncertain).
- "login" (context): removal +2.64, masking -1.39, toward yes (uncertain).
- "7" (context): removal -0.37, masking +2.10, toward no (uncertain).
- "user" (context): removal +0.23, masking -0.50, toward yes (uncertain).
- "":" (context): removal +0.10, masking -0.70, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "login", the answer becomes no (score -0.72). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("login", "k", "ok") moves the score back by +13.60 toward the other answer; the sum of their individual weights is +13.23.
Out of 100 removals of 3 randomly drawn words, 0 move the score back at least as much: p = 0.010.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
