# log_delay_1

Question: "Will the delivery arrive on time?"

File:
- "The driver is called Marco."
- "A storm has closed the only road to the town."
- "The parcel contains books."
- "The delivery truck broke down this morning."

## Answer

The model answers **no**: P(yes) = 15.3%, score m = z_yes − z_no = -2.86.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 85.7%, score +2.99.
The file therefore flips the answer.

- Whole file: removal -5.84, masking +0.25, toward no (uncertain).
- Whole question: removal +3.84, masking -0.58, toward yes (uncertain).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The delivery truck broke down this morning.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The parcel contains books.": removal +3.14, masking +1.47, toward yes (established).
- "The driver is called Marco.": removal +1.84, masking -0.10, toward yes (uncertain).
- "The delivery truck broke down this morning.": removal -1.73, masking -1.02, toward no (established).
- "A storm has closed the only road to the town.": removal +0.34, masking +1.43, toward yes (established).

## Flip

Removing the 1 sentences that support the answer ("The delivery truck broke down this morning.") does not change it (final score -1.13).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.91, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.61, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): -0.20, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "delivery", "delivery", "Marco". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
