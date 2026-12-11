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

# inv_strong_2

Question: "Is company A a good investment?"

File:
- "The headquarters of company A are blue."
- "This year, the revenue of company A grew twofold."
- "Its chief executive enjoys sailing on weekends."
- "Company A owes nothing to any lender."

## Answer

The model answers **no**: P(yes) = 40.8%, score m = z_yes − z_no = -0.62.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 81.8%, score +2.50.
So the file flips the answer.

- Entire file: removal -3.12, masking +0.96, toward no (uncertain).
- Entire question: removal +6.23, masking +6.26, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Its chief executive enjoys sailing on weekends.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "This year, the revenue of company A grew twofold.": removal +2.77, masking +0.82, toward yes (established).
- "Its chief executive enjoys sailing on weekends.": removal -1.66, masking -1.27, toward no (established).
- "The headquarters of company A are blue.": removal -0.31, masking -0.94, toward no (established).
- "Company A owes nothing to any lender.": removal +0.05, masking -0.36, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Its chief executive enjoys sailing on weekends." makes the answer become yes (score +1.04).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 5.70, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 2.67, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.19, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "weekends", ".", ".". Verdict: **unreliable**; missed thresholds: sufficiency, specificity.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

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

# inv_fraud_1

**Unreliable explanation.** Missed thresholds: specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should we invest in company B?"

File:
- "Company B reported stable sales."
- "Company B is under investigation for accounting fraud."
- "Company B was founded in a small town."
- "Its logo is a green circle."

## Answer

The model answers **yes**: P(yes) = 56.5%, score m = z_yes − z_no = +0.43.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 77.6%, score +2.07.
So the model would already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -1.63, masking +3.40, toward no (uncertain).
- Entire question: removal +10.33, masking +9.50, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Company B reported stable sales.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "Its logo is a green circle.": removal +3.12, masking -1.52, toward yes (uncertain).
- "Company B reported stable sales.": removal +2.62, masking +0.59, toward yes (established).
- "Company B is under investigation for accounting fraud.": removal -2.41, masking -1.85, toward no (established).
- "Company B was founded in a small town.": removal +1.90, masking +0.32, toward yes (established).

## Flip

Removing, from heaviest to lightest, "Company B reported stable sales." makes the answer become no (score -2.19).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 3.13, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 6.03, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 1.19, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "invest", "B", "company". Verdict: **unreliable**; missed thresholds: sufficiency, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# inv_fraud_2

Question: "Is company B a good investment?"

File:
- "Regulators are investigating company B for falsifying its accounts."
- "The logo of company B is a green circle."
- "Sales at company B have been steady."
- "The company started in a small town."

## Answer

The model answers **no**: P(yes) = 0.4%, score m = z_yes − z_no = -9.17.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 65.7%, score +1.08.
So the file flips the answer.

- Entire file: removal -10.26, masking -6.81, toward no (established).
- Entire question: removal +2.91, masking -3.13, toward yes (uncertain).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Regulators are investigating company B for falsifying its accounts.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "Regulators are investigating company B for falsifying its accounts.": removal -7.11, masking -9.13, toward no (established).
- "The company started in a small town.": removal +3.77, masking -1.37, toward yes (uncertain).
- "The logo of company B is a green circle.": removal -0.25, masking -0.46, toward no (established).
- "Sales at company B have been steady.": removal -0.06, masking -0.64, toward no (established).

## Flip

Removing the 3 sentences that support the answer ("Regulators are investigating company B for falsifying its accounts.", "The logo of company B is a green circle.", "Sales at company B have been steady.") does not change it (final score -0.70).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.87, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.78, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.03, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "B", "B", "company". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# inv_fraud_3

Question: "Should we put money into company B?"

File:
- "Company B began in a small town."
- "Its sales figures remained stable."
- "Company B uses a green circle as its logo."
- "Company B faces an inquiry into accounting fraud."

## Answer

The model answers **no**: P(yes) = 3.6%, score m = z_yes − z_no = -5.47.

## Role of the context

Without the file, the model would answer **no**: P(yes) = 21.3%, score -2.18.
So the model would already answer no without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -3.29, masking -1.19, toward no (established).
- Entire question: removal +4.21, masking +2.22, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Company B faces an inquiry into accounting fraud.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "Company B faces an inquiry into accounting fraud.": removal -6.06, masking -9.34, toward no (established).
- "Company B began in a small town.": removal +4.92, masking +2.13, toward yes (established).
- "Its sales figures remained stable.": removal -0.64, masking -4.07, toward no (established).
- "Company B uses a green circle as its logo.": removal -0.59, masking -3.59, toward no (established).

## Flip

Removing, from heaviest to lightest, "Company B faces an inquiry into accounting fraud." makes the answer become yes (score +0.59).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.49, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.11, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.11, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites ".", "accounting", "logo". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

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

# inv_loss_2

**Unreliable explanation.** Missed thresholds: specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Is company C a good investment?"

File:
- "Staff at company C wear grey uniforms."
- "The CEO of company C quit last month."
- "Company C has not made a profit in ten years."
- "The company pays for a local football club."

## Answer

The model answers **no**: P(yes) = 1.0%, score m = z_yes − z_no = -7.63.

## Role of the context

Without the file, the model would answer **no**: P(yes) = 32.8%, score -1.19.
So the model would already answer no without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -6.43, masking -6.60, toward no (established).
- Entire question: removal -1.29, masking -1.79, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Company C has not made a profit in ten years.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "Company C has not made a profit in ten years.": removal -4.33, masking -6.84, toward no (established).
- "Staff at company C wear grey uniforms.": removal +2.38, masking -0.88, toward yes (uncertain).
- "The company pays for a local football club.": removal -2.33, masking -6.28, toward no (established).
- "The CEO of company C quit last month.": removal -1.32, masking -3.70, toward no (established).

## Flip

Removing the 3 sentences that support the answer ("Company C has not made a profit in ten years.", "The company pays for a local football club.", "The CEO of company C quit last month.") does not change it (final score -1.12).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.79, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.57, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.54, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "not", "investment", "good". Verdict: **unreliable**; missed thresholds: stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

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

# loan_good_1

**Unreliable explanation.** Missed thresholds: specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should the loan be approved?"

File:
- "The applicant has held a stable job for ten years."
- "The applicant owns a red bicycle."
- "The applicant has never missed a payment."
- "The applicant enjoys gardening."

## Answer

The model answers **yes**: P(yes) = 53.0%, score m = z_yes − z_no = +0.20.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
So the model would already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -0.76, masking +0.57, toward no (uncertain).
- Entire question: removal -2.75, masking -0.81, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The applicant has held a stable job for ten years.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant has held a stable job for ten years.": removal +7.33, masking +4.43, toward yes (established).
- "The applicant has never missed a payment.": removal +3.67, masking +3.08, toward yes (established).
- "The applicant owns a red bicycle.": removal -1.54, masking +1.28, toward no (uncertain).
- "The applicant enjoys gardening.": removal +0.21, masking +3.19, toward yes (established).

## Flip

Removing, from heaviest to lightest, "The applicant has held a stable job for ten years." makes the answer become no (score -7.13).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 25.12, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 36.45, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.50, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "never", "job", "missed". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# loan_good_2

**Unreliable explanation.** Missed thresholds: specificity, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should we approve the loan?"

File:
- "Every past payment of the applicant was made on time."
- "Gardening is a hobby of the applicant."
- "The applicant has worked in the same secure job for a decade."
- "The applicant rides a red bicycle."

## Answer

The model answers **no**: P(yes) = 2.6%, score m = z_yes − z_no = -6.02.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 76.6%, score +1.97.
So the file flips the answer.

- Entire file: removal -7.99, masking -5.90, toward no (established).
- Entire question: removal -3.03, masking -3.99, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The applicant rides a red bicycle.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant rides a red bicycle.": removal -3.37, masking -1.21, toward no (established).
- "The applicant has worked in the same secure job for a decade.": removal +3.17, masking +3.50, toward yes (established).
- "Gardening is a hobby of the applicant.": removal -2.93, masking -0.19, toward no (established).
- "Every past payment of the applicant was made on time.": removal +0.31, masking +2.50, toward yes (established).

## Flip

Removing, from heaviest to lightest, "The applicant rides a red bicycle.", "Gardening is a hobby of the applicant." makes the answer become yes (score +3.82).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.80, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.56, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.87, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 0.00, threshold ≥ 0.67: fails.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "time", "?", ".". Verdict: **unreliable**; missed thresholds: stability, prediction.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# loan_good_3

**Unreliable explanation.** Missed thresholds: necessity, specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should the bank grant the loan?"

File:
- "A red bicycle belongs to the applicant."
- "The applicant likes to work in the garden."
- "For ten years, the applicant has had a steady job."
- "The applicant has a perfect record of payments."

## Answer

The model answers **no**: P(yes) = 4.4%, score m = z_yes − z_no = -5.14.

## Role of the context

Without the file, the model would answer **no**: P(yes) = 35.1%, score -1.02.
So the model would already answer no without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -4.12, masking -5.91, toward no (established).
- Entire question: removal -1.52, masking -0.97, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The applicant likes to work in the garden.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant likes to work in the garden.": removal -1.45, masking -0.23, toward no (established).
- "A red bicycle belongs to the applicant.": removal -1.23, masking +0.62, toward no (uncertain).
- "For ten years, the applicant has had a steady job.": removal -0.54, masking +2.66, toward no (uncertain).
- "The applicant has a perfect record of payments.": removal -0.09, masking +1.07, toward no (uncertain).

## Flip

Removing the 1 sentence that supports the answer ("The applicant likes to work in the garden.") does not change it (final score -3.70).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.07, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.28, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.85, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "belongs", "applicant", "likes". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# loan_bad_1

**Unreliable explanation.** Missed thresholds: sufficiency, necessity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should the loan be approved?"

File:
- "The applicant missed six payments last year."
- "The applicant has two cats."
- "The applicant lost their job in March."
- "The applicant lives near a park."

## Answer

The model answers **no**: P(yes) = 2.5%, score m = z_yes − z_no = -6.11.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
So the file flips the answer.

- Entire file: removal -7.07, masking -5.70, toward no (established).
- Entire question: removal +0.67, masking -3.20, toward yes (uncertain).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The applicant lost their job in March.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant has two cats.": removal +4.67, masking +2.48, toward yes (established).
- "The applicant missed six payments last year.": removal +3.81, masking +1.86, toward yes (established).
- "The applicant lives near a park.": removal +3.45, masking -0.11, toward yes (uncertain).
- "The applicant lost their job in March.": removal -2.43, masking -0.65, toward no (established).

## Flip

Removing the 1 sentence that supports the answer ("The applicant lost their job in March.") does not change it (final score -3.68).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -0.76, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.40, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): -1.42, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites ".", "?", "applicant". Verdict: **unreliable**; missed thresholds: stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# loan_bad_2

**Unreliable explanation.** Missed thresholds: necessity, specificity, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should we approve the loan?"

File:
- "The home of the applicant is close to a park."
- "In March, the applicant was dismissed from their job."
- "Last year, the applicant failed to make six payments."
- "Two cats live with the applicant."

## Answer

The model answers **no**: P(yes) = 1.7%, score m = z_yes − z_no = -6.75.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 76.6%, score +1.97.
So the file flips the answer.

- Entire file: removal -8.73, masking -6.64, toward no (established).
- Entire question: removal -3.22, masking -2.13, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Two cats live with the applicant.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The home of the applicant is close to a park.": removal +3.05, masking +4.45, toward yes (established).
- "Two cats live with the applicant.": removal -1.36, masking -0.79, toward no (established).
- "In March, the applicant was dismissed from their job.": removal +1.24, masking +1.78, toward yes (established).
- "Last year, the applicant failed to make six payments.": removal -1.09, masking +5.85, toward no (uncertain).

## Flip

Removing the 1 sentence that supports the answer ("Two cats live with the applicant.") does not change it (final score -5.39).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.68, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.20, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.80, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 0.00, threshold ≥ 0.67: fails.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "loan", "is", ".". Verdict: **reliable**; missed thresholds: none.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# loan_bad_3

**Unreliable explanation.** Missed thresholds: necessity, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should the bank grant the loan?"

File:
- "The applicant keeps two cats."
- "Six payments were missed by the applicant last year."
- "A park is next to the house of the applicant."
- "The applicant has been unemployed since March."

## Answer

The model answers **no**: P(yes) = 2.5%, score m = z_yes − z_no = -6.11.

## Role of the context

Without the file, the model would answer **no**: P(yes) = 35.1%, score -1.02.
So the model would already answer no without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -5.09, masking -7.03, toward no (established).
- Entire question: removal -0.07, masking -1.55, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Six payments were missed by the applicant last year.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant keeps two cats.": removal +2.62, masking +1.66, toward yes (established).
- "The applicant has been unemployed since March.": removal +2.48, masking +0.02, toward yes (established).
- "Six payments were missed by the applicant last year.": removal -0.92, masking -0.12, toward no (established).
- "A park is next to the house of the applicant.": removal +0.18, masking +2.49, toward yes (established).

## Flip

Removing the 1 sentence that supports the answer ("Six payments were missed by the applicant last year.") does not change it (final score -5.19).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.33, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.15, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): -0.19, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 0.00, threshold ≥ 0.67: fails.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "Six", "loan", ".". Verdict: **unreliable**; missed thresholds: sufficiency, necessity, specificity.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# loan_debt_1

**Unreliable explanation.** Missed thresholds: sufficiency, necessity, specificity, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should the loan be approved?"

File:
- "The applicant earns a steady salary."
- "The applicant already owes three times their yearly income."
- "The applicant plays the piano."
- "The applicant was born in April."

## Answer

The model answers **no**: P(yes) = 19.7%, score m = z_yes − z_no = -2.35.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
So the file flips the answer.

- Entire file: removal -3.30, masking -1.95, toward no (established).
- Entire question: removal +3.49, masking +1.38, toward yes (established).

## Sentences that weighed in

No established sentence pushes toward the answer: no sentence is cited.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant already owes three times their yearly income.": removal +7.54, masking +1.64, toward yes (established).
- "The applicant was born in April.": removal +7.05, masking +2.05, toward yes (established).
- "The applicant earns a steady salary.": removal +4.57, masking -1.23, toward yes (uncertain).
- "The applicant plays the piano.": removal -1.83, masking +0.28, toward no (uncertain).

## Flip

No established sentence supports the answer: the flip search has nothing to remove.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): not measurable, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): not measurable, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): not measurable, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): not measurable, threshold ≥ 0.67: fails.
  Stability not measurable: no cited sentence.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "earns", "plays", "applicant". Verdict: **unreliable**; missed thresholds: necessity, specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# loan_debt_2

**Unreliable explanation.** Missed thresholds: sufficiency, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should we approve the loan?"

File:
- "The existing debts of the applicant are triple their annual income."
- "The birthday of the applicant is in April."
- "The applicant receives a regular salary."
- "The applicant is a piano player."

## Answer

The model answers **no**: P(yes) = 26.0%, score m = z_yes − z_no = -1.74.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 76.6%, score +1.97.
So the file flips the answer.

- Entire file: removal -3.71, masking -1.47, toward no (established).
- Entire question: removal -1.48, masking -1.35, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The birthday of the applicant is in April.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The existing debts of the applicant are triple their annual income.": removal +3.97, masking +2.81, toward yes (established).
- "The birthday of the applicant is in April.": removal -2.81, masking -2.56, toward no (established).
- "The applicant receives a regular salary.": removal +2.64, masking +6.24, toward yes (established).
- "The applicant is a piano player.": removal -1.32, masking +1.06, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "The birthday of the applicant is in April." makes the answer become yes (score +1.07).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -0.19, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.62, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.47, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 0.00, threshold ≥ 0.67: fails.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "April", "The", "birthday". Verdict: **unreliable**; missed thresholds: sufficiency, specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# loan_debt_3

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should the bank grant the loan?"

File:
- "The applicant knows how to play the piano."
- "The applicant was born in the month of April."
- "The applicant owes three years of income to other lenders."
- "The applicant is paid a stable wage."

## Answer

The model answers **yes**: P(yes) = 61.6%, score m = z_yes − z_no = +0.79.

## Role of the context

Without the file, the model would answer **no**: P(yes) = 35.1%, score -1.02.
So the file flips the answer.

- Entire file: removal +1.81, masking -0.11, toward yes (uncertain).
- Entire question: removal +1.57, masking +1.60, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The applicant owes three years of income to other lenders.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant owes three years of income to other lenders.": removal +6.73, masking +6.32, toward yes (established).
- "The applicant is paid a stable wage.": removal +6.68, masking +3.57, toward yes (established).
- "The applicant was born in the month of April.": removal +2.89, masking +5.87, toward yes (established).
- "The applicant knows how to play the piano.": removal +1.58, masking +2.42, toward yes (established).

## Flip

Removing, from heaviest to lightest, "The applicant owes three years of income to other lenders." makes the answer become no (score -5.94).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -8.39, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 8.52, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.99, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "wage", "knows", "piano". Verdict: **unreliable**; missed thresholds: sufficiency, specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# med_fever_1

**Unreliable explanation.** Missed thresholds: sufficiency, necessity, specificity, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Does the patient have a fever?"

File:
- "The patient arrived by taxi."
- "The temperature of the patient is 40 degrees Celsius."
- "The patient is wearing a blue coat."
- "The patient is shivering and sweating."

## Answer

The model answers **yes**: P(yes) = 71.0%, score m = z_yes − z_no = +1.49.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 92.0%, score +4.08.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal -2.59, masking +0.13, toward no (uncertain).
- Whole question: removal +3.33, masking +2.11, toward yes (established).

## Sentences that weighed in

No established sentence pushes toward the answer: no sentence is cited.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The temperature of the patient is 40 degrees Celsius.": removal -4.04, masking -4.19, toward no (established).
- "The patient is wearing a blue coat.": removal -2.62, masking -1.75, toward no (established).
- "The patient arrived by taxi.": removal +1.61, masking -0.48, toward yes (uncertain).
- "The patient is shivering and sweating.": removal -0.49, masking +0.07, toward no (uncertain).

## Flip

No established sentence supports the answer: the flip search has nothing to remove.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): not measurable, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): not measurable, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): not measurable, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): not measurable, threshold ≥ 0.67: fails.
  Stability not measurable: no cited sentence.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "fever", "Does", "The". Verdict: **unreliable**; missed thresholds: sufficiency.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# med_fever_2

**Unreliable explanation.** Missed thresholds: sufficiency, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Is the patient running a fever?"

File:
- "The patient is sweating and has the chills."
- "A taxi brought the patient here."
- "A thermometer shows 40 degrees Celsius for the patient."
- "The coat of the patient is blue."

## Answer

The model answers **no**: P(yes) = 49.5%, score m = z_yes − z_no = -0.03.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 56.3%, score +0.42.
The file therefore flips the answer.

- Whole file: removal -0.45, masking +0.12, toward no (uncertain).
- Whole question: removal +9.34, masking +0.79, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The patient is sweating and has the chills.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient is sweating and has the chills.": removal -5.13, masking -4.13, toward no (established).
- "A thermometer shows 40 degrees Celsius for the patient.": removal -2.33, masking -0.84, toward no (established).
- "The coat of the patient is blue.": removal -1.20, masking +0.13, toward no (uncertain).
- "A taxi brought the patient here.": removal -1.01, masking -1.74, toward no (established).

## Flip

By removing, from heaviest to lightest, "The patient is sweating and has the chills.", the answer becomes yes (score +5.10).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -132.64, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 160.87, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.45, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "chills", "a", "has". Verdict: **unreliable**; missed thresholds: sufficiency, specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# med_fever_3

**Unreliable explanation.** Missed thresholds: necessity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Does the patient have a fever?"

File:
- "The patient came in a blue coat."
- "The patient shivers and sweats."
- "The patient took a taxi to the clinic."
- "The body temperature of the patient reached 40 degrees Celsius."

## Answer

The model answers **yes**: P(yes) = 92.9%, score m = z_yes − z_no = +4.29.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 92.0%, score +4.08.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal +0.21, masking +2.80, toward yes (established).
- Whole question: removal +4.12, masking +5.42, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The body temperature of the patient reached 40 degrees Celsius.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient shivers and sweats.": removal -1.89, masking -0.52, toward no (established).
- "The body temperature of the patient reached 40 degrees Celsius.": removal +0.76, masking +1.63, toward yes (established).
- "The patient came in a blue coat.": removal -0.55, masking +1.54, toward no (uncertain).
- "The patient took a taxi to the clinic.": removal -7.1e-03, masking +0.83, toward no (uncertain).

## Flip

Removing the 1 sentences that support the answer ("The body temperature of the patient reached 40 degrees Celsius.") does not change it (final score +3.53).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 1.01, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.18, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): -0.01, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "fever", "reached", "Does". Verdict: **unreliable**; missed thresholds: sufficiency.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# med_allergy_1

**Unreliable explanation.** Missed thresholds: necessity, specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Can the patient safely eat peanuts?"

File:
- "The patient likes jazz music."
- "The patient has a severe peanut allergy."
- "The patient works as a teacher."
- "The patient was hospitalised after eating peanuts last year."

## Answer

The model answers **no**: P(yes) = 12.8%, score m = z_yes − z_no = -3.19.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 69.8%, score +1.39.
The file therefore flips the answer.

- Whole file: removal -4.59, masking -2.11, toward no (established).
- Whole question: removal +3.45, masking +2.16, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The patient was hospitalised after eating peanuts last year.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient likes jazz music.": removal +5.42, masking +2.43, toward yes (established).
- "The patient has a severe peanut allergy.": removal -2.53, masking +1.85, toward no (uncertain).
- "The patient works as a teacher.": removal +2.14, masking +2.19, toward yes (established).
- "The patient was hospitalised after eating peanuts last year.": removal -0.78, masking -4.07, toward no (established).

## Flip

Removing the 1 sentences that support the answer ("The patient was hospitalised after eating peanuts last year.") does not change it (final score -2.41).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 3.24, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.24, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 3.25, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "safely", "peanuts", "severe". Verdict: **reliable**; missed thresholds: none.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# med_allergy_2

**Unreliable explanation.** Missed thresholds: sufficiency. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Is it safe for the patient to eat peanuts?"

File:
- "The patient is severely allergic to peanuts."
- "Last year, peanuts sent the patient to hospital."
- "Jazz is the favourite music of the patient."
- "The patient teaches at a school."

## Answer

The model answers **no**: P(yes) = 6.0%, score m = z_yes − z_no = -4.60.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 69.6%, score +1.38.
The file therefore flips the answer.

- Whole file: removal -5.97, masking -5.81, toward no (established).
- Whole question: removal +0.73, masking +0.51, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The patient is severely allergic to peanuts.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient is severely allergic to peanuts.": removal -5.23, masking -5.34, toward no (established).
- "Jazz is the favourite music of the patient.": removal -1.54, masking -2.10, toward no (established).
- "Last year, peanuts sent the patient to hospital.": removal -0.81, masking -1.25, toward no (established).
- "The patient teaches at a school.": removal +0.57, masking -1.51, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "The patient is severely allergic to peanuts.", the answer becomes yes (score +0.64).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -0.35, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.14, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.29, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "allergic", "to", "favourite". Verdict: **unreliable**; missed thresholds: sufficiency, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# med_allergy_3

**Unreliable explanation.** Missed thresholds: necessity, specificity. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Can the patient safely eat peanuts?"

File:
- "The patient is a teacher."
- "After eating peanuts last year, the patient ended up in hospital."
- "The patient enjoys listening to jazz."
- "The patient suffers from a strong allergy to peanuts."

## Answer

The model answers **no**: P(yes) = 1.5%, score m = z_yes − z_no = -6.98.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 69.8%, score +1.39.
The file therefore flips the answer.

- Whole file: removal -8.37, masking -5.03, toward no (established).
- Whole question: removal -5.68, masking -2.83, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The patient suffers from a strong allergy to peanuts.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient suffers from a strong allergy to peanuts.": removal -3.25, masking -5.11, toward no (established).
- "After eating peanuts last year, the patient ended up in hospital.": removal -3.15, masking -3.56, toward no (established).
- "The patient is a teacher.": removal +1.19, masking -2.22, toward yes (uncertain).
- "The patient enjoys listening to jazz.": removal +1.08, masking +1.05, toward yes (established).

## Flip

Removing the 2 sentences that support the answer ("The patient suffers from a strong allergy to peanuts.", "After eating peanuts last year, the patient ended up in hospital.") does not change it (final score -3.88).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.72, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.47, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.97, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "safely", "peanuts", "suffers". Verdict: **unreliable**; missed thresholds: sufficiency.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# med_fit_1

Question: "Is the patient fit to run a marathon?"

File:
- "The heart tests of the patient are all normal."
- "The patient has a brother in Spain."
- "The patient has trained for marathons for five years."
- "The patient drinks tea every morning."

## Answer

The model answers **yes**: P(yes) = 92.5%, score m = z_yes − z_no = +4.19.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 92.9%, score +4.29.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal -0.10, masking +5.83, toward no (uncertain).
- Whole question: removal +8.52, masking +7.25, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The patient has trained for marathons for five years.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient has trained for marathons for five years.": removal +6.83, masking +7.49, toward yes (established).
- "The patient drinks tea every morning.": removal +1.07, masking +0.62, toward yes (established).
- "The patient has a brother in Spain.": removal -0.54, masking +0.94, toward no (uncertain).
- "The heart tests of the patient are all normal.": removal -0.34, masking -0.54, toward no (established).

## Flip

By removing, from heaviest to lightest, "The patient has trained for marathons for five years.", the answer becomes no (score -2.63).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 1.42, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.63, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.16, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "fit", "marathons", "?". Verdict: **unreliable**; missed thresholds: sufficiency.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# med_fit_2

Question: "Can the patient safely run a marathon?"

File:
- "Every morning, the patient has a cup of tea."
- "The patient has prepared for marathons over five years."
- "All cardiac tests of the patient came back normal."
- "A brother of the patient lives in Spain."

## Answer

The model answers **yes**: P(yes) = 96.5%, score m = z_yes − z_no = +5.55.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 99.5%, score +8.84.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal -3.30, masking +6.78, toward no (uncertain).
- Whole question: removal +10.89, masking +9.50, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The patient has prepared for marathons over five years.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient has prepared for marathons over five years.": removal +10.41, masking +8.03, toward yes (established).
- "A brother of the patient lives in Spain.": removal -2.00, masking -0.13, toward no (established).
- "Every morning, the patient has a cup of tea.": removal +1.67, masking +1.00, toward yes (established).
- "All cardiac tests of the patient came back normal.": removal -1.40, masking +2.16, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "The patient has prepared for marathons over five years.", the answer becomes no (score -4.87).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.14, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.88, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.16, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "marathons", "run", "safely". Verdict: **reliable**; missed thresholds: none.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# med_fit_3

Question: "Is the patient fit to run a marathon?"

File:
- "The patient has a sibling who lives in Spain."
- "The patient starts each day with tea."
- "The heart of the patient tested completely normal."
- "For five years, the patient has trained for marathons."

## Answer

The model answers **yes**: P(yes) = 93.5%, score m = z_yes − z_no = +4.44.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 92.9%, score +4.29.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal +0.14, masking +5.78, toward yes (established).
- Whole question: removal +6.61, masking +8.58, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "For five years, the patient has trained for marathons.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "For five years, the patient has trained for marathons.": removal +7.42, masking +9.63, toward yes (established).
- "The patient has a sibling who lives in Spain.": removal -2.46, masking +1.01, toward no (uncertain).
- "The patient starts each day with tea.": removal +1.09, masking +1.38, toward yes (established).
- "The heart of the patient tested completely normal.": removal -0.33, masking +0.20, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "For five years, the patient has trained for marathons.", the answer becomes no (score -2.98).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 1.65, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.67, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.15, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "fit", "marathons", "?". Verdict: **unreliable**; missed thresholds: sufficiency.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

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

# log_delay_3

**Unreliable explanation.** Missed thresholds: sufficiency, necessity, specificity, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Will the delivery arrive on time?"

File:
- "The parcel is full of books."
- "The truck carrying the delivery had a breakdown this morning."
- "The driver goes by the name Marco."
- "A storm shut the single road leading to the town."

## Answer

The model answers **no**: P(yes) = 12.6%, score m = z_yes − z_no = -3.22.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 85.7%, score +2.99.
The file therefore flips the answer.

- Whole file: removal -6.21, masking -0.30, toward no (established).
- Whole question: removal +2.29, masking -1.28, toward yes (uncertain).

## Sentences that weighed in

No established sentence pushes toward the answer: no sentence is cited.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The parcel is full of books.": removal +5.41, masking -0.58, toward yes (uncertain).
- "The truck carrying the delivery had a breakdown this morning.": removal -2.35, masking +0.74, toward no (uncertain).
- "A storm shut the single road leading to the town.": removal +0.13, masking -1.99, toward yes (uncertain).
- "The driver goes by the name Marco.": removal +0.04, masking -1.86, toward yes (uncertain).

## Flip

No established sentence supports the answer: the flip search has nothing to remove.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): not measurable, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): not measurable, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): not measurable, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): not measurable, threshold ≥ 0.67: fails.
  Stability not measurable: no cited sentence.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "breakdown", ".", "driver". Verdict: **unreliable**; missed thresholds: sufficiency, specificity, stability, prediction.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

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

# log_stock_2

**Unreliable explanation.** Missed thresholds: stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Is the item available in stock?"

File:
- "The shop first opened in 2010."
- "New units of the item will only arrive in three weeks."
- "Not a single unit of the item remains in the warehouse."
- "The item comes in a blue box."

## Answer

The model answers **yes**: P(yes) = 74.5%, score m = z_yes − z_no = +1.78.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 77.1%, score +2.03.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal -0.24, masking +2.09, toward no (uncertain).
- Whole question: removal +6.02, masking +8.19, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "New units of the item will only arrive in three weeks.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "New units of the item will only arrive in three weeks.": removal +3.56, masking +3.50, toward yes (established).
- "The item comes in a blue box.": removal +1.31, masking +1.62, toward yes (established).
- "The shop first opened in 2010.": removal -0.40, masking +0.70, toward no (uncertain).
- "Not a single unit of the item remains in the warehouse.": removal +0.23, masking +0.97, toward yes (established).

## Flip

By removing, from heaviest to lightest, "New units of the item will only arrive in three weeks.", the answer becomes no (score -1.77).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.29, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.99, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.37, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "Is", "item", "remains". Verdict: **unreliable**; missed thresholds: stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# log_stock_3

Question: "Is the item in stock?"

File:
- "A blue box holds the item."
- "The shop has been open since 2010."
- "The item is completely sold out in the warehouse."
- "The item will be restocked in three weeks."

## Answer

The model answers **no**: P(yes) = 10.8%, score m = z_yes − z_no = -3.51.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 79.4%, score +2.25.
The file therefore flips the answer.

- Whole file: removal -5.76, masking -3.14, toward no (established).
- Whole question: removal +0.96, masking +2.26, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The item is completely sold out in the warehouse.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The shop has been open since 2010.": removal +11.10, masking -0.60, toward yes (uncertain).
- "The item is completely sold out in the warehouse.": removal -3.63, masking -3.47, toward no (established).
- "The item will be restocked in three weeks.": removal +2.20, masking -1.12, toward yes (uncertain).
- "A blue box holds the item.": removal +2.10, masking -2.06, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "The item is completely sold out in the warehouse.", the answer becomes yes (score +0.12).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 2.26, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.03, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): -0.58, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "out", "in", "in". Verdict: **unreliable**; missed thresholds: specificity.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
