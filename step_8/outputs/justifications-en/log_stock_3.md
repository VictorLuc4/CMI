# log_stock_3

Question: "Is the item in stock?"

File:
- "A blue box holds the item."
- "The shop has been open since 2010."
- "The item is completely sold out in the warehouse."
- "The item will be restocked in three weeks."

## Answer

The model answers **no**: P(yes) = 10.8%, score m = z_yes − z_no = -3.51.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 79.4%, score +2.25.
The file therefore flips the answer.

- Whole file: removal -5.76, masking -3.14, toward no (established).
- Whole question: removal +0.96, masking +2.26, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The item is completely sold out in the warehouse.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The shop has been open since 2010.": removal +11.10, masking -0.60, toward yes (uncertain).
- "The item is completely sold out in the warehouse.": removal -3.63, masking -3.47, toward no (established).
- "The item will be restocked in three weeks.": removal +2.20, masking -1.12, toward yes (uncertain).
- "A blue box holds the item.": removal +2.10, masking -2.06, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "The item is completely sold out in the warehouse.", the answer becomes yes (score +0.12).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 2.26, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.03, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): -0.58, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "out", "in", "in". Verdict: **unreliable**; missed thresholds: specificity.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
