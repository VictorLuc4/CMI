# inv_loss_1

**Unreliable explanation.** Missed thresholds: sufficiency, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should we invest in company C?"

File:
- "Company C has lost money every year for a decade."
- "Company C sponsors a local football team."
- "Its chief executive resigned last month."
- "Its employees wear grey uniforms."

## Answer

The model answers **yes**: P(yes) = 81.6%, score m = z_yes − z_no = +2.49.

## Role of the context

Without the file, the model would answer **no**: P(yes) = 16.1%, score -2.75.
So the file flips the answer.

- Entire file: removal +5.24, masking +5.80, toward yes (established).
- Entire question: removal +4.34, masking +4.97, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Its employees wear grey uniforms.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "Its employees wear grey uniforms.": removal +1.76, masking +0.56, toward yes (established).
- "Its chief executive resigned last month.": removal +0.87, masking +1.86, toward yes (established).
- "Company C has lost money every year for a decade.": removal -0.58, masking +1.20, toward no (uncertain).
- "Company C sponsors a local football team.": removal +0.12, masking +3.12, toward yes (established).

## Flip

Removing, from heaviest to lightest, "Its employees wear grey uniforms.", "Its chief executive resigned last month." makes the answer become no (score -1.63).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -1.93, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.71, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.49, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "company", "C", "?". Verdict: **unreliable**; missed thresholds: sufficiency, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
