# inv_strong_3

**Unreliable explanation.** Missed thresholds: necessity. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should we put money into company A?"

File:
- "The boss of company A is a keen sailor."
- "Company A carries zero debt."
- "The offices of the company are painted blue."
- "Sales at company A doubled over the past year."

## Answer

The model answers **no**: P(yes) = 23.8%, score m = z_yes − z_no = -1.93.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 94.9%, score +4.87.
So the file flips the answer.

- Entire file: removal -6.81, masking -0.42, toward no (established).
- Entire question: removal +5.45, masking +5.58, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The boss of company A is a keen sailor.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "Sales at company A doubled over the past year.": removal +3.34, masking -0.43, toward yes (uncertain).
- "The offices of the company are painted blue.": removal +2.90, masking +3.79, toward yes (established).
- "Company A carries zero debt.": removal +2.19, masking +2.41, toward yes (established).
- "The boss of company A is a keen sailor.": removal -0.41, masking -3.09, toward no (established).

## Flip

Removing the 1 sentence that supports the answer ("The boss of company A is a keen sailor.") does not change it (final score -1.53).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 2.59, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.21, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): -5.37, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites ".", "sailor", ".". Verdict: **unreliable**; missed thresholds: sufficiency, specificity.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
