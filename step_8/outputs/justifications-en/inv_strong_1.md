# inv_strong_1

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should we invest in company A?"

File:
- "Company A doubled its revenue this year."
- "Company A has no debt."
- "The CEO of company A likes sailing."
- "Its headquarters are painted blue."

## Answer

The model answers **yes**: P(yes) = 85.6%, score m = z_yes − z_no = +2.97.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 95.5%, score +5.08.
So the model would already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -2.11, masking +2.28, toward no (uncertain).
- Entire question: removal +5.87, masking +6.13, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Its headquarters are painted blue.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "Its headquarters are painted blue.": removal +2.69, masking +0.08, toward yes (established).
- "Company A has no debt.": removal +2.28, masking +4.15, toward yes (established).
- "Company A doubled its revenue this year.": removal +1.35, masking -0.21, toward yes (uncertain).
- "The CEO of company A likes sailing.": removal -0.81, masking +0.66, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Its headquarters are painted blue.", "Company A has no debt." makes the answer become no (score -1.61).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -0.77, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.91, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.85, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "invest", "debt", "no". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
