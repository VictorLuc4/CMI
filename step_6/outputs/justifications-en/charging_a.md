# charging_a

Context: "{"device": "phone", "charging": true}"
Question: "Is the phone charging?"

## Answer

The model answers **yes**: P(yes) = 96.1%, score m = z_yes − z_no = +5.33.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 76.7%, score +1.98.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.34, masking +6.94, toward yes (established).
- Whole question: removal +1.98, masking +5.75, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "device" (context): removal +5.46, masking +5.21, toward yes (established).
- "charging" (context): removal +5.36, masking +5.36, toward yes (established).
- "charging" (question): removal +4.24, masking +1.69, toward yes (established).
- "phone" (question): removal +3.65, masking +0.47, toward yes (established).
- "true" (context): removal +2.63, masking +0.73, toward yes (established).
- "phone" (context): removal +2.14, masking +1.09, toward yes (established).
- "":" (context): removal +1.24, masking +2.54, toward yes (established).
- ""," (context): removal +1.15, masking +1.44, toward yes (established).
- "":" (context): removal +0.09, masking +0.33, toward yes (established).
- "the" (question): removal +0.04, masking +2.91, toward yes (established).

Against the answer yes:
- "}" (context): removal -0.32, masking -0.04, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Is" (question): removal +2.79, masking -0.52, toward yes (uncertain).
- """ (context): removal -1.75, masking +0.82, toward no (uncertain).
- "{"" (context): removal -1.26, masking +3.86, toward no (uncertain).
- """ (context): removal -0.73, masking +3.20, toward no (uncertain).
- "?" (question): removal -0.45, masking +0.62, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "device", the answer becomes no (score -0.13). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("device", "charging", "charging") moves the score back by +6.70 toward the other answer; the sum of their individual weights is +15.05.
Out of 100 removals of 3 randomly drawn words, 19 move the score back at least as much: p = 0.198.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
