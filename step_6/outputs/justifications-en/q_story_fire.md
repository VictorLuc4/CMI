# q_story_fire

Context: "In this story, fire is cold. The hero lives in a castle."
Question: "Is fire cold?"

## Answer

The model answers **yes**: P(yes) = 93.2%, score m = z_yes − z_no = +4.36.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 62.3%, score +0.84.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.53, masking +7.17, toward yes (established).
- Whole question: removal +9.73, masking +10.19, toward yes (established).
- Sentence "In this story, fire is cold.": removal +7.45, masking +7.19, toward yes (established).
- Sentence "The hero lives in a castle.": removal +0.02, masking -2.85, toward yes (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fire" (question): removal +10.42, masking +9.48, toward yes (established).
- "Is" (question): removal +8.20, masking +14.43, toward yes (established).
- "cold" (context): removal +7.27, masking +8.70, toward yes (established).
- "fire" (context): removal +6.36, masking +5.12, toward yes (established).
- "story" (context): removal +4.02, masking +2.97, toward yes (established).
- "a" (context): removal +1.55, masking +1.19, toward yes (established).
- "In" (context): removal +1.24, masking +1.74, toward yes (established).
- "this" (context): removal +0.91, masking +1.65, toward yes (established).
- "in" (context): removal +0.52, masking +1.07, toward yes (established).
- "," (context): removal +0.22, masking +3.35, toward yes (established).

Against the answer yes:
- "." (context): removal -0.97, masking -2.06, toward no (established).
- "castle" (context): removal -0.10, masking -2.04, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal +1.81, masking -0.56, toward yes (uncertain).
- "cold" (question): removal -1.42, masking +1.31, toward no (uncertain).
- "hero" (context): removal -1.41, masking +0.47, toward no (uncertain).
- "." (context): removal -1.07, masking +0.66, toward no (uncertain).
- "The" (context): removal -1.01, masking +0.14, toward no (uncertain).
- "lives" (context): removal -0.75, masking +0.28, toward no (uncertain).
- "is" (context): removal -0.31, masking +0.03, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "fire" makes the answer become no (score -6.05). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("fire", "Is", "cold") moves the score back by +7.52 toward the other answer; the sum of their individual weights is +25.89.
Out of 100 removals of 3 randomly drawn words, 25 move the score back at least as much: p = 0.257.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
