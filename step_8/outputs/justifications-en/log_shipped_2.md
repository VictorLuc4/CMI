# log_shipped_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Has the order been sent?"

File:
- "The customer has a flat on the third floor."
- "The parcel was scanned by a courier while in transit."
- "The roof of the warehouse is red."
- "On Monday, the order departed from the warehouse."

## Answer

The model answers **yes**: P(yes) = 77.9%, score m = z_yes − z_no = +2.10.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 83.9%, score +2.75.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal -0.65, masking +5.34, toward no (uncertain).
- Whole question: removal +5.23, masking +6.59, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "On Monday, the order departed from the warehouse.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "On Monday, the order departed from the warehouse.": removal +3.68, masking +1.98, toward yes (established).
- "The parcel was scanned by a courier while in transit.": removal +2.21, masking +4.50, toward yes (established).
- "The roof of the warehouse is red.": removal -0.31, masking +0.13, toward no (uncertain).
- "The customer has a flat on the third floor.": removal -0.22, masking +0.14, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "On Monday, the order departed from the warehouse.", the answer becomes no (score -1.57).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -1.20, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.75, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.60, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "sent", "Has", "Monday". Verdict: **reliable**; missed thresholds: none.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
