# allergy_a

Context: "Mia is allergic to eggs."
Question: "Is Mia allergic to eggs?"

## Answer

The model answers **yes**: P(yes) = 99.6%, score m = z_yes − z_no = +9.21.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 69.5%, score +1.37.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +7.84, masking +8.40, toward yes (established).
- Whole question: removal +7.67, masking +4.58, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "eggs" (context): removal +7.12, masking +3.87, toward yes (established).
- "eggs" (question): removal +6.68, masking +6.39, toward yes (established).
- "allergic" (context): removal +4.77, masking +0.83, toward yes (established).
- "Is" (question): removal +3.26, masking +3.70, toward yes (established).
- "Mia" (context): removal +2.96, masking +3.65, toward yes (established).
- "allergic" (question): removal +2.85, masking +0.38, toward yes (established).
- "is" (context): removal +2.56, masking +1.22, toward yes (established).
- "to" (context): removal +1.64, masking +2.95, toward yes (established).
- "to" (question): removal +1.14, masking +3.39, toward yes (established).
- "." (context): removal +0.98, masking +2.47, toward yes (established).
- "?" (question): removal +0.91, masking +5.55, toward yes (established).
- "Mia" (question): removal +0.26, masking +2.23, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

None: for each word, the two references agree or the effect is zero.

## Flip

Removing, from heaviest to lightest, "eggs", "eggs", "allergic", the answer becomes no (score -2.82). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("eggs", "eggs", "allergic") moves the score back by +12.03 toward the other answer; the sum of their individual weights is +18.57.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
