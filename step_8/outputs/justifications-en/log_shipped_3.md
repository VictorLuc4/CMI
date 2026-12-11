# log_shipped_3

Question: "Has the order been shipped?"

File:
- "The warehouse is covered by a red roof."
- "The order was dispatched from the warehouse on Monday."
- "The customer lives three floors up."
- "A courier recorded the parcel on its way."

## Answer

The model answers **yes**: P(yes) = 98.8%, score m = z_yes − z_no = +7.31.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 91.1%, score +3.88.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal +3.43, masking +7.27, toward yes (established).
- Whole question: removal +13.76, masking +12.13, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The order was dispatched from the warehouse on Monday.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The order was dispatched from the warehouse on Monday.": removal +5.67, masking +8.21, toward yes (established).
- "The customer lives three floors up.": removal +1.39, masking +1.89, toward yes (established).
- "A courier recorded the parcel on its way.": removal +0.51, masking +0.51, toward yes (established).
- "The warehouse is covered by a red roof.": removal -0.30, masking -0.73, toward no (established).

## Flip

By removing, from heaviest to lightest, "The order was dispatched from the warehouse on Monday.", "The customer lives three floors up.", the answer becomes no (score -0.33).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.94, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.78, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.24, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "shipped", "dispatched", "Monday". Verdict: **reliable**; missed thresholds: none.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
