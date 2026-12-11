# log_stock_1

Question: "Is the item in stock?"

File:
- "The warehouse has zero units of the item left."
- "The item is sold in a blue box."
- "The next delivery of the item is in three weeks."
- "The shop opened in 2010."

## Answer

The model answers **no**: P(yes) = 0.1%, score m = z_yes − z_no = -11.68.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 79.4%, score +2.25.
The file therefore flips the answer.

- Whole file: removal -13.93, masking -11.30, toward no (established).
- Whole question: removal -9.57, masking -6.29, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The warehouse has zero units of the item left.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The warehouse has zero units of the item left.": removal -8.56, masking -11.69, toward no (established).
- "The shop opened in 2010.": removal -4.27, masking -0.39, toward no (established).
- "The item is sold in a blue box.": removal +4.11, masking +3.44, toward yes (established).
- "The next delivery of the item is in three weeks.": removal -1.37, masking +0.35, toward no (uncertain).

## Flip

Removing the 2 sentences that support the answer ("The warehouse has zero units of the item left.", "The shop opened in 2010.") does not change it (final score -1.59).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.04, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.73, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.50, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "zero", "in", "stock". Verdict: **unreliable**; missed thresholds: specificity.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
