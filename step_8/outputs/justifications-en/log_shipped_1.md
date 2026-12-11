# log_shipped_1

Question: "Has the order been shipped?"

File:
- "The order left the warehouse on Monday."
- "The warehouse has a red roof."
- "A courier scanned the parcel in transit."
- "The customer lives on the third floor."

## Answer

The model answers **yes**: P(yes) = 95.1%, score m = z_yes − z_no = +4.94.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 91.1%, score +3.88.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal +1.06, masking +4.78, toward yes (established).
- Whole question: removal +12.72, masking +9.77, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The order left the warehouse on Monday.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The order left the warehouse on Monday.": removal +6.95, masking +6.04, toward yes (established).
- "The customer lives on the third floor.": removal +1.67, masking +1.35, toward yes (established).
- "A courier scanned the parcel in transit.": removal +1.66, masking +2.74, toward yes (established).
- "The warehouse has a red roof.": removal +1.49, masking +0.12, toward yes (established).

## Flip

By removing, from heaviest to lightest, "The order left the warehouse on Monday.", the answer becomes no (score -2.01).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.84, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.41, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.24, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "shipped", "the", "Has". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
