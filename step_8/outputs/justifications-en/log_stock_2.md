# log_stock_2

**Unreliable explanation.** Missed thresholds: stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Is the item available in stock?"

File:
- "The shop first opened in 2010."
- "New units of the item will only arrive in three weeks."
- "Not a single unit of the item remains in the warehouse."
- "The item comes in a blue box."

## Answer

The model answers **yes**: P(yes) = 74.5%, score m = z_yes − z_no = +1.78.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 77.1%, score +2.03.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal -0.24, masking +2.09, toward no (uncertain).
- Whole question: removal +6.02, masking +8.19, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "New units of the item will only arrive in three weeks.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "New units of the item will only arrive in three weeks.": removal +3.56, masking +3.50, toward yes (established).
- "The item comes in a blue box.": removal +1.31, masking +1.62, toward yes (established).
- "The shop first opened in 2010.": removal -0.40, masking +0.70, toward no (uncertain).
- "Not a single unit of the item remains in the warehouse.": removal +0.23, masking +0.97, toward yes (established).

## Flip

By removing, from heaviest to lightest, "New units of the item will only arrive in three weeks.", the answer becomes no (score -1.77).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.29, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.99, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.37, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "Is", "item", "remains". Verdict: **unreliable**; missed thresholds: stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
