# inv_loss_3

**Unreliable explanation.** Missed thresholds: specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should we put money into company C?"

File:
- "A local football team is sponsored by company C."
- "For ten years in a row, company C has lost money."
- "The workers of company C dress in grey uniforms."
- "Last month, the head of company C stepped down."

## Answer

The model answers **no**: P(yes) = 18.2%, score m = z_yes − z_no = -2.50.

## Role of the context

Without the file, the model would answer **no**: P(yes) = 3.0%, score -5.80.
So the model would already answer no without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal +3.31, masking +2.51, toward yes (established).
- Entire question: removal +4.51, masking -0.22, toward yes (uncertain).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "A local football team is sponsored by company C.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "A local football team is sponsored by company C.": removal -2.29, masking -3.79, toward no (established).
- "Last month, the head of company C stepped down.": removal -1.61, masking -1.11, toward no (established).
- "The workers of company C dress in grey uniforms.": removal -0.58, masking +2.57, toward no (uncertain).
- "For ten years in a row, company C has lost money.": removal +0.50, masking -1.60, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "A local football team is sponsored by company C.", "Last month, the head of company C stepped down." makes the answer become yes (score +2.45).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 1.35, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.92, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.70, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites ".", "C", "stepped". Verdict: **unreliable**; missed thresholds: sufficiency, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
