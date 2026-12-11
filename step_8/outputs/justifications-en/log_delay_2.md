# log_delay_2

**Unreliable explanation.** Missed thresholds: necessity. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Will the delivery be on time?"

File:
- "The only road to the town is blocked by a storm."
- "This morning, the delivery truck stopped working."
- "Marco is the name of the driver."
- "Books are inside the parcel."

## Answer

The model answers **no**: P(yes) = 0.5%, score m = z_yes − z_no = -8.75.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 75.0%, score +1.83.
The file therefore flips the answer.

- Whole file: removal -10.58, masking -7.38, toward no (established).
- Whole question: removal -4.68, masking -4.81, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "This morning, the delivery truck stopped working.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "Books are inside the parcel.": removal +3.68, masking -1.06, toward yes (uncertain).
- "This morning, the delivery truck stopped working.": removal -3.39, masking -4.15, toward no (established).
- "The only road to the town is blocked by a storm.": removal +2.54, masking -3.53, toward yes (uncertain).
- "Marco is the name of the driver.": removal -0.93, masking -1.77, toward no (established).

## Flip

Removing the 2 sentences that support the answer ("This morning, the delivery truck stopped working.", "Marco is the name of the driver.") does not change it (final score -3.90).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.96, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.39, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.27, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "stopped", "be", "Will". Verdict: **unreliable**; missed thresholds: stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
