# door_a

Context: "The door is open."
Question: "Is the door open?"

## Answer

The model answers **yes**: P(yes) = 99.9%, score m = z_yes − z_no = +11.17.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.7%, score +6.22.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.94, masking +8.35, toward yes (established).
- Whole question: removal +1.69, masking +2.74, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "door" (context): removal +5.34, masking +5.36, toward yes (established).
- "open" (context): removal +4.55, masking +5.09, toward yes (established).
- "open" (question): removal +4.17, masking +6.18, toward yes (established).
- "door" (question): removal +2.25, masking +3.66, toward yes (established).
- "Is" (question): removal +1.84, masking +1.60, toward yes (established).
- "is" (context): removal +0.73, masking +4.48, toward yes (established).
- "?" (question): removal +0.18, masking +2.38, toward yes (established).
- "." (context): removal +0.15, masking +1.12, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "The" (context): removal -1.09, masking +2.45, toward no (uncertain).
- "the" (question): removal -0.36, masking +4.17, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "door", "open", "open", the answer becomes no (score -0.65). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("door", "open", "open") moves the score back by +11.82 toward the other answer; the sum of their individual weights is +14.06.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
