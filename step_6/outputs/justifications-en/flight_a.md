# flight_a

Context: "{"flight": "LH-400", "status": "delayed"}"
Question: "Is the flight delayed?"

## Answer

The model answers **yes**: P(yes) = 99.9%, score m = z_yes − z_no = +11.36.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 74.1%, score +1.75.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +9.61, masking +12.35, toward yes (established).
- Whole question: removal +9.44, masking +11.03, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "delayed" (context): removal +13.32, masking +12.69, toward yes (established).
- "status" (context): removal +10.30, masking +4.34, toward yes (established).
- "delayed" (question): removal +7.89, masking +10.14, toward yes (established).
- "flight" (context): removal +2.91, masking +1.10, toward yes (established).
- "flight" (question): removal +2.69, masking +1.94, toward yes (established).
- "Is" (question): removal +2.63, masking +4.89, toward yes (established).
- "?" (question): removal +1.84, masking +4.77, toward yes (established).
- "LH" (context): removal +1.37, masking +0.93, toward yes (established).
- """ (context): removal +0.52, masking +2.70, toward yes (established).
- "":" (context): removal +0.30, masking +2.21, toward yes (established).
- "{"" (context): removal +0.21, masking +1.75, toward yes (established).
- "}" (context): removal +0.18, masking +3.85, toward yes (established).
- "400" (context): removal +0.18, masking +1.14, toward yes (established).
- """ (context): removal +0.12, masking +0.68, toward yes (established).
- """ (context): removal +0.03, masking +3.25, toward yes (established).
- "-" (context): removal +0.01, masking +2.16, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "the" (question): removal -1.10, masking +1.49, toward no (uncertain).
- "":" (context): removal -0.89, masking +5.13, toward no (uncertain).
- ""," (context): removal -0.78, masking +1.97, toward no (uncertain).
- """ (context): removal -0.33, masking +3.13, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "delayed", the answer becomes no (score -1.96). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("delayed", "status", "delayed") moves the score back by +12.57 toward the other answer; the sum of their individual weights is +31.51.
Out of 100 removals of 3 randomly drawn words, 14 move the score back at least as much: p = 0.149.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
