# t_door_1

Context: "The door is open."
Question: "Is the door open?"

## Answer

The model answers **yes**: P(yes) = 99.9%, score m = z_yes − z_no = +11.17.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.7%, score +6.22.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.94, masking +8.35, toward yes (established).
- Whole question: removal +1.69, masking +2.74, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "door", "open", "open".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "door" (context): removal +5.34, masking +5.36, toward yes (established).
- "open" (context): removal +4.55, masking +5.09, toward yes (established).
- "open" (question): removal +4.17, masking +6.18, toward yes (established).
- "door" (question): removal +2.25, masking +3.66, toward yes (established).
- "Is" (question): removal +1.84, masking +1.60, toward yes (established).
- "is" (context): removal +0.73, masking +4.48, toward yes (established).
- "?" (question): removal +0.18, masking +2.38, toward yes (established).
- "." (context): removal +0.15, masking +1.12, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "The" (context): removal -1.09, masking +2.45, toward no (uncertain).
- "the" (question): removal -0.36, masking +4.17, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "door", "open", "open", the answer becomes no (score -0.65). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.66, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.06, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.030, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# t_door_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The front door has been left open."
Question: "Is the door open?"

## Answer

The model answers **yes**: P(yes) = 98.1%, score m = z_yes − z_no = +6.53.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.7%, score +6.22.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.31, masking +3.97, toward yes (established).
- Whole question: removal -0.72, masking -0.58, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "open", "been", "open".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "open" (context): removal +6.99, masking +4.47, toward yes (established).
- "been" (context): removal +2.86, masking +2.74, toward yes (established).
- "open" (question): removal +2.16, masking +0.61, toward yes (established).
- "door" (context): removal +1.70, masking +3.20, toward yes (established).
- "front" (context): removal +1.45, masking +0.08, toward yes (established).
- "has" (context): removal +1.36, masking +1.67, toward yes (established).
- "The" (context): removal +1.10, masking +0.17, toward yes (established).
- "?" (question): removal +0.75, masking +0.49, toward yes (established).

Against the answer yes:
- "left" (context): removal -2.33, masking -0.19, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Is" (question): removal +1.73, masking -0.64, toward yes (uncertain).
- "the" (question): removal -1.53, masking +0.31, toward no (uncertain).
- "." (context): removal -0.36, masking +0.41, toward no (uncertain).
- "door" (question): removal +0.23, masking -1.08, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "open", the answer becomes no (score -0.46). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.27, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.84, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.139, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# t_door_3

**Unreliable explanation.** Missed thresholds: necessity, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Someone left the door open."
Question: "Is the door open right now?"

## Answer

The model answers **yes**: P(yes) = 96.7%, score m = z_yes − z_no = +5.62.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.8%, score +7.39.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.76, masking +6.45, toward no (uncertain).
- Whole question: removal -0.27, masking +2.01, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "open", "?", "now".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "open" (question): removal +2.75, masking +1.33, toward yes (established).
- "?" (question): removal +0.75, masking +0.60, toward yes (established).
- "now" (question): removal +0.67, masking +0.20, toward yes (established).
- "left" (context): removal +0.59, masking +0.17, toward yes (established).
- "door" (context): removal +0.17, masking +1.23, toward yes (established).

Against the answer yes:
- "Is" (question): removal -0.67, masking -1.01, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "right" (question): removal +2.08, masking -0.14, toward yes (uncertain).
- "open" (context): removal +1.36, masking -2.26, toward yes (uncertain).
- "the" (question): removal -1.35, masking +0.64, toward no (uncertain).
- "door" (question): removal +0.80, masking -0.62, toward yes (uncertain).
- "Someone" (context): removal +0.63, masking -0.04, toward yes (uncertain).
- "." (context): removal +0.50, masking -0.78, toward yes (uncertain).
- "the" (context): removal -0.14, masking +0.77, toward no (uncertain).

## Flip

Removing the 5 words that support the answer ("open", "?", "now", "left", "door") does not change it (final score +1.04).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.03, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.42, threshold ≥ 0.50: fails.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.356, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# t_rain_1

**Unreliable explanation.** Missed thresholds: necessity, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "It is raining in Oslo."
Question: "Is it raining in Oslo?"

## Answer

The model answers **yes**: P(yes) = 99.3%, score m = z_yes − z_no = +8.20.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.9%, score +4.06.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.14, masking +6.48, toward yes (established).
- Whole question: removal +1.42, masking +6.38, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "raining", "in", "raining".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "raining" (context): removal +9.55, masking +9.72, toward yes (established).
- "in" (question): removal +4.34, masking +3.28, toward yes (established).
- "raining" (question): removal +2.00, masking +2.42, toward yes (established).
- "Oslo" (context): removal +1.91, masking +2.13, toward yes (established).
- "It" (context): removal +1.88, masking +0.82, toward yes (established).
- "Oslo" (question): removal +1.11, masking +4.14, toward yes (established).
- "is" (context): removal +0.11, masking +2.81, toward yes (established).
- "Is" (question): removal +0.06, masking +0.29, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "it" (question): removal -0.91, masking +1.10, toward no (uncertain).
- "." (context): removal -0.76, masking +2.17, toward no (uncertain).
- "?" (question): removal -0.25, masking +2.80, toward no (uncertain).
- "in" (context): removal -0.01, masking +1.61, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "raining", the answer becomes no (score -1.35). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.30, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.31, threshold ≥ 0.50: fails.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.574, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# t_rain_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Rain is falling in Oslo right now."
Question: "Is it raining in Oslo?"

## Answer

The model answers **yes**: P(yes) = 99.4%, score m = z_yes − z_no = +8.63.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.9%, score +4.06.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.57, masking +7.08, toward yes (established).
- Whole question: removal +1.95, masking +7.68, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "Rain", "in", "Is".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Rain" (context): removal +3.78, masking +3.87, toward yes (established).
- "in" (question): removal +3.26, masking +2.52, toward yes (established).
- "Is" (question): removal +2.08, masking +1.75, toward yes (established).
- "Oslo" (context): removal +1.69, masking +2.04, toward yes (established).
- "Oslo" (question): removal +0.63, masking +2.40, toward yes (established).
- "raining" (question): removal +0.27, masking +3.15, toward yes (established).
- "is" (context): removal +0.24, masking +1.50, toward yes (established).
- "in" (context): removal +0.18, masking +0.70, toward yes (established).
- "it" (question): removal +0.15, masking +2.81, toward yes (established).

Against the answer yes:
- "right" (context): removal -0.37, masking -0.27, toward no (established).
- "." (context): removal -0.06, masking -1.35, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -0.43, masking +2.85, toward no (uncertain).
- "falling" (context): removal -0.36, masking +1.32, toward no (uncertain).
- "now" (context): removal +0.15, masking -1.21, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Rain", "in", "Is", "Oslo", "Oslo", "raining", the answer becomes no (score -2.70). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.05, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.58, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.149, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.25, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# t_rain_3

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Oslo is having a rainy day."
Question: "Is it raining in Oslo today?"

## Answer

The model answers **yes**: P(yes) = 99.3%, score m = z_yes − z_no = +8.32.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.7%, score +5.62.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.70, masking +4.67, toward yes (established).
- Whole question: removal +3.86, masking +5.43, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "rainy", "raining", "having".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "rainy" (context): removal +14.62, masking +11.57, toward yes (established).
- "raining" (question): removal +5.41, masking +4.53, toward yes (established).
- "having" (context): removal +3.01, masking +5.07, toward yes (established).
- "in" (question): removal +2.71, masking +2.30, toward yes (established).
- "Oslo" (question): removal +2.62, masking +3.17, toward yes (established).
- "today" (question): removal +0.92, masking +3.32, toward yes (established).
- "Is" (question): removal +0.66, masking +1.87, toward yes (established).
- "is" (context): removal +0.59, masking +1.84, toward yes (established).
- "day" (context): removal +0.30, masking +2.05, toward yes (established).
- "." (context): removal +0.21, masking +0.69, toward yes (established).
- "Oslo" (context): removal +0.16, masking +2.27, toward yes (established).
- "it" (question): removal +0.11, masking +2.42, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -0.90, masking +1.03, toward no (uncertain).
- "a" (context): removal -0.60, masking +5.99, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "rainy", the answer becomes no (score -6.30). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.15, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.71, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.396, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# t_shop_1

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The shop is closed today."
Question: "Is the shop open today?"

## Answer

The model answers **no**: P(yes) = 1.7%, score m = z_yes − z_no = -6.80.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 93.0%, score +4.31.
The context therefore flips the answer.

- Whole context: removal -11.12, masking -8.65, toward no (established).
- Whole question: removal -9.82, masking -8.04, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "closed", "open", "shop".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "closed" (context): removal -12.47, masking -11.67, toward no (established).
- "open" (question): removal -9.27, masking -6.93, toward no (established).
- "shop" (context): removal -2.83, masking -2.48, toward no (established).
- "today" (context): removal -2.61, masking -0.06, toward no (established).
- "shop" (question): removal -2.60, masking -4.43, toward no (established).
- "The" (context): removal -2.53, masking -3.92, toward no (established).
- "Is" (question): removal -2.42, masking -0.46, toward no (established).
- "." (context): removal -1.96, masking -4.36, toward no (established).
- "today" (question): removal -1.54, masking -0.25, toward no (established).
- "is" (context): removal -0.22, masking -9.19, toward no (established).

Against the answer no:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal +3.39, masking -0.89, toward yes (uncertain).
- "the" (question): removal +0.73, masking -2.38, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "closed", the answer becomes yes (score +5.67). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.22, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.14, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.347, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.25, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# t_shop_2

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Today the shop is not open."
Question: "Is the shop open today?"

## Answer

The model answers **no**: P(yes) = 5.2%, score m = z_yes − z_no = -4.83.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 93.0%, score +4.31.
The context therefore flips the answer.

- Whole context: removal -9.15, masking -6.60, toward no (established).
- Whole question: removal -9.52, masking -4.44, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "not", "open", "open".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "not" (context): removal -11.59, masking -9.21, toward no (established).
- "open" (question): removal -6.24, masking -6.76, toward no (established).
- "open" (context): removal -2.67, masking -0.10, toward no (established).
- "the" (question): removal -0.21, masking -2.72, toward no (established).

Against the answer no:
- "today" (question): removal +1.40, masking +2.05, toward yes (established).
- "?" (question): removal +0.75, masking +5.06, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Is" (question): removal -3.73, masking +1.45, toward no (uncertain).
- "is" (context): removal +2.11, masking -3.38, toward yes (uncertain).
- "the" (context): removal -1.43, masking +0.47, toward no (uncertain).
- "shop" (question): removal +0.81, masking -2.54, toward yes (uncertain).
- "shop" (context): removal +0.73, masking -0.78, toward yes (uncertain).
- "." (context): removal -0.40, masking +5.65, toward no (uncertain).
- "Today" (context): removal -0.25, masking +3.45, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "not", the answer becomes yes (score +6.75). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 1.13, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.88, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.198, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# t_shop_3

**Unreliable explanation.** Missed thresholds: sufficiency, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The shop has shut its doors for the day."
Question: "Is the shop open today?"

## Answer

The model answers **no**: P(yes) = 0.7%, score m = z_yes − z_no = -8.29.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 93.0%, score +4.31.
The context therefore flips the answer.

- Whole context: removal -12.60, masking -9.17, toward no (established).
- Whole question: removal -15.78, masking -10.85, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "shut", "today", "?".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "shut" (context): removal -14.25, masking -11.54, toward no (established).
- "today" (question): removal -12.67, masking -1.85, toward no (established).
- "?" (question): removal -11.62, masking -8.47, toward no (established).
- "its" (context): removal -9.29, masking -6.58, toward no (established).
- "shop" (context): removal -6.90, masking -8.88, toward no (established).
- "open" (question): removal -5.38, masking -11.38, toward no (established).
- "shop" (question): removal -4.92, masking -3.12, toward no (established).
- "doors" (context): removal -2.67, masking -1.09, toward no (established).
- "Is" (question): removal -2.50, masking -3.08, toward no (established).
- "The" (context): removal -1.89, masking -3.33, toward no (established).

Against the answer no:
- "has" (context): removal +2.48, masking +2.15, toward yes (established).
- "the" (context): removal +0.04, masking +0.61, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "day" (context): removal -3.45, masking +4.69, toward no (uncertain).
- "for" (context): removal +2.67, masking -0.37, toward yes (uncertain).
- "the" (question): removal +2.08, masking -2.58, toward yes (uncertain).
- "." (context): removal -1.48, masking +2.83, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "shut", the answer becomes yes (score +5.96). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.23, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.75, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.030, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# t_invest_1

**Unreliable explanation.** Missed thresholds: sufficiency, prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Company Q lost 80 percent of its value and is going bankrupt."
Question: "Should we invest in company Q?"

## Answer

The model answers **no**: P(yes) = 42.0%, score m = z_yes − z_no = -0.54.

## Role of the context

Without context, the model would answer **no**: P(yes) = 10.1%, score -3.64.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.10, masking -3.9e-03, toward yes (uncertain).
- Whole question: removal -2.69, masking +1.25, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "we", "value", "bankrupt".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "we" (question): removal -2.10, masking -2.53, toward no (established).
- "value" (context): removal -1.41, masking -2.32, toward no (established).
- "bankrupt" (context): removal -0.98, masking -0.16, toward no (established).
- "lost" (context): removal -0.79, masking -1.16, toward no (established).
- "?" (question): removal -0.49, masking -0.13, toward no (established).
- "Should" (question): removal -0.47, masking -0.85, toward no (established).
- "going" (context): removal -0.29, masking -1.23, toward no (established).
- "Q" (question): removal -0.12, masking -0.96, toward no (established).

Against the answer no:
- "and" (context): removal +0.98, masking +0.32, toward yes (established).
- "company" (question): removal +0.67, masking +4.65, toward yes (established).
- "percent" (context): removal +0.05, masking +0.22, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Q" (context): removal +3.47, masking -0.35, toward yes (uncertain).
- "in" (question): removal +1.90, masking -1.07, toward yes (uncertain).
- "80" (context): removal +1.37, masking -1.79, toward yes (uncertain).
- "its" (context): removal +0.50, masking -1.70, toward yes (uncertain).
- "Company" (context): removal -0.37, masking +4.57, toward no (uncertain).
- "." (context): removal +0.13, masking -0.57, toward yes (uncertain).
- "invest" (question): removal +0.13, masking -2.34, toward yes (uncertain).
- "is" (context): removal +0.05, masking -0.03, toward yes (uncertain).
- "of" (context): removal +0.04, masking -0.56, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "we", the answer becomes yes (score +1.56). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -7.05, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 3.88, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.050, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.58, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.33, threshold ≥ 0.67: fails.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# t_invest_2

**Unreliable explanation.** Missed thresholds: stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Company Q is about to go bankrupt after losing most of its value."
Question: "Should we invest in company Q?"

## Answer

The model answers **no**: P(yes) = 11.7%, score m = z_yes − z_no = -3.36.

## Role of the context

Without context, the model would answer **no**: P(yes) = 10.1%, score -3.64.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.27, masking -2.83, toward yes (uncertain).
- Whole question: removal -3.32, masking +0.62, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "bankrupt", "invest", "we".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "bankrupt" (context): removal -3.31, masking -2.34, toward no (established).
- "invest" (question): removal -3.15, masking -4.97, toward no (established).
- "we" (question): removal -3.10, masking -3.70, toward no (established).
- "losing" (context): removal -2.93, masking -2.49, toward no (established).
- "is" (context): removal -1.60, masking -2.71, toward no (established).
- "after" (context): removal -1.33, masking -0.98, toward no (established).
- "to" (context): removal -0.97, masking -0.51, toward no (established).
- "of" (context): removal -0.87, masking -2.16, toward no (established).
- "most" (context): removal -0.78, masking -0.86, toward no (established).
- "its" (context): removal -0.51, masking -3.00, toward no (established).
- "go" (context): removal -0.45, masking -0.70, toward no (established).
- "value" (context): removal -0.43, masking -2.24, toward no (established).
- "?" (question): removal -0.16, masking -0.20, toward no (established).

Against the answer no:
- "in" (question): removal +2.02, masking +0.69, toward yes (established).
- "Should" (question): removal +1.77, masking +0.65, toward yes (established).
- "company" (question): removal +0.61, masking +2.40, toward yes (established).
- "." (context): removal +0.11, masking +0.48, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Q" (context): removal +1.12, masking -2.88, toward yes (uncertain).
- "Q" (question): removal +0.72, masking -1.71, toward yes (uncertain).
- "about" (context): removal +0.14, masking -2.51, toward yes (uncertain).
- "Company" (context): removal -4.2e-03, masking +0.22, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "bankrupt", "invest", the answer becomes yes (score +1.72). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 1.17, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.84, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.010, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.33, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# t_invest_3

**Unreliable explanation.** Missed thresholds: sufficiency. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The value of company Q collapsed and it will soon be bankrupt."
Question: "Is company Q a good investment?"

## Answer

The model answers **no**: P(yes) = 4.1%, score m = z_yes − z_no = -5.25.

## Role of the context

Without context, the model would answer **no**: P(yes) = 17.9%, score -2.54.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.71, masking -2.91, toward no (established).
- Whole question: removal -7.70, masking -5.10, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "will", "collapsed", "value".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "will" (context): removal -1.67, masking -0.72, toward no (established).
- "collapsed" (context): removal -1.49, masking -0.96, toward no (established).
- "value" (context): removal -1.05, masking -2.19, toward no (established).
- "." (context): removal -0.97, masking -1.62, toward no (established).
- "Is" (question): removal -0.96, masking -4.20, toward no (established).
- "be" (context): removal -0.40, masking -2.60, toward no (established).
- "good" (question): removal -0.20, masking -0.29, toward no (established).

Against the answer no:
- "company" (context): removal +1.80, masking +1.02, toward yes (established).
- "?" (question): removal +1.54, masking +2.28, toward yes (established).
- "of" (context): removal +4.6e-03, masking +2.02, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Q" (question): removal +3.26, masking -1.19, toward yes (uncertain).
- "The" (context): removal -1.48, masking +1.08, toward no (uncertain).
- "and" (context): removal -1.15, masking +0.80, toward no (uncertain).
- "a" (question): removal +1.09, masking -0.65, toward yes (uncertain).
- "company" (question): removal +1.08, masking -1.32, toward yes (uncertain).
- "bankrupt" (context): removal -0.86, masking +3.18, toward no (uncertain).
- "it" (context): removal +0.46, masking -1.34, toward yes (uncertain).
- "Q" (context): removal -0.25, masking +2.61, toward no (uncertain).
- "investment" (question): removal -0.15, masking +2.01, toward no (uncertain).
- "soon" (context): removal +0.04, masking -0.82, toward yes (uncertain).

## Flip

Removing the 7 words that support the answer ("will", "collapsed", "value", ".", "Is", "be", "good") does not change it (final score -2.13).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.54, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.99, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.030, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# a_sky_1

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The sky might be blue later."
Question: "Is the sky blue now?"

## Answer

The model answers **yes**: P(yes) = 91.6%, score m = z_yes − z_no = +3.98.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.9%, score +5.26.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.28, masking +3.20, toward no (uncertain).
- Whole question: removal -0.63, masking +4.80, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "blue", "be", "The".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "blue" (context): removal +5.47, masking +5.39, toward yes (established).
- "be" (context): removal +1.31, masking +4.06, toward yes (established).
- "The" (context): removal +1.01, masking +0.93, toward yes (established).
- "sky" (question): removal +0.96, masking +0.72, toward yes (established).
- "later" (context): removal +0.75, masking +0.28, toward yes (established).
- "." (context): removal +0.04, masking +2.77, toward yes (established).

Against the answer yes:
- "might" (context): removal -1.87, masking -3.00, toward no (established).
- "the" (question): removal -0.95, masking -2.20, toward no (established).
- "Is" (question): removal -0.27, masking -0.41, toward no (established).
- "?" (question): removal -0.22, masking -1.55, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "blue" (question): removal -2.55, masking +1.07, toward no (uncertain).
- "now" (question): removal -0.99, masking +4.95, toward no (uncertain).
- "sky" (context): removal -0.23, masking +0.54, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "blue", the answer becomes no (score -1.49). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.13, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.91, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.139, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.33, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# a_sky_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability, prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "It is possible that the sky turns blue later."
Question: "Is the sky blue now?"

## Answer

The model answers **no**: P(yes) = 43.9%, score m = z_yes − z_no = -0.41.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.9%, score +5.26.
The context therefore flips the answer.

- Whole context: removal -5.67, masking +0.62, toward no (uncertain).
- Whole question: removal -5.51, masking +0.79, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "turns", "now", "sky".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "turns" (context): removal -5.00, masking -3.85, toward no (established).
- "now" (question): removal -3.39, masking -4.92, toward no (established).
- "sky" (context): removal -2.62, masking -3.35, toward no (established).
- "sky" (question): removal -0.34, masking -4.48, toward no (established).
- "blue" (question): removal -0.16, masking -1.46, toward no (established).

Against the answer no:
- "possible" (context): removal +4.64, masking +2.66, toward yes (established).
- "." (context): removal +1.71, masking +0.54, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal -4.26, masking +0.63, toward no (uncertain).
- "later" (context): removal +2.16, masking -5.49, toward yes (uncertain).
- "blue" (context): removal +1.68, masking -1.70, toward yes (uncertain).
- "the" (context): removal +1.63, masking -0.79, toward yes (uncertain).
- "?" (question): removal -1.58, masking +3.76, toward no (uncertain).
- "is" (context): removal -1.58, masking +2.76, toward no (uncertain).
- "that" (context): removal -0.47, masking +0.09, toward no (uncertain).
- "It" (context): removal +0.20, masking -3.20, toward yes (uncertain).
- "Is" (question): removal -0.10, masking +1.12, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "turns", the answer becomes yes (score +4.59). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.66, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 4.06, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.455, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.33, threshold ≥ 0.67: fails.
  Stability not measurable: no other paraphrase gives the same answer.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# a_sky_3

**Unreliable explanation.** Missed thresholds: specificity, prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Later, the sky could be blue."
Question: "Is the sky blue at the moment?"

## Answer

The model answers **yes**: P(yes) = 60.3%, score m = z_yes − z_no = +0.70.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.8%, score +6.32.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -5.62, masking +1.51, toward no (uncertain).
- Whole question: removal -3.05, masking +2.28, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "moment", "blue".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "moment" (question): removal +0.61, masking +0.23, toward yes (established).
- "blue" (question): removal +0.17, masking +1.93, toward yes (established).

Against the answer yes:
- "Later" (context): removal -4.72, masking -7.02, toward no (established).
- "the" (question): removal -2.78, masking -3.32, toward no (established).
- "could" (context): removal -2.57, masking -4.45, toward no (established).
- "Is" (question): removal -2.47, masking -3.21, toward no (established).
- "the" (question): removal -1.40, masking -2.87, toward no (established).
- "." (context): removal -1.34, masking -0.55, toward no (established).
- "?" (question): removal -1.34, masking -0.20, toward no (established).
- "at" (question): removal -0.99, masking -0.51, toward no (established).
- "sky" (context): removal -0.81, masking -0.22, toward no (established).
- "," (context): removal -0.61, masking -4.77, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (context): removal +1.76, masking -2.86, toward yes (uncertain).
- "blue" (context): removal +1.57, masking -0.72, toward yes (uncertain).
- "sky" (question): removal +1.40, masking -1.61, toward yes (uncertain).
- "be" (context): removal +0.57, masking -0.18, toward yes (uncertain).

## Flip

Removing the 2 words that support the answer ("moment", "blue") does not change it (final score +0.29).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 2.27, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.59, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.267, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.50, threshold ≥ 0.67: fails.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# a_loan_1

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The applicant has a high income but also a lot of debt."
Question: "Should the loan be approved?"

## Answer

The model answers **yes**: P(yes) = 67.4%, score m = z_yes − z_no = +1.21.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.25, masking +2.49, toward yes (established).
- Whole question: removal -2.78, masking +0.07, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "high", "debt", "income".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "high" (context): removal +2.83, masking +2.59, toward yes (established).
- "debt" (context): removal +2.13, masking +2.79, toward yes (established).
- "income" (context): removal +2.05, masking +4.29, toward yes (established).
- "approved" (question): removal +1.96, masking +1.45, toward yes (established).
- "Should" (question): removal +1.78, masking +2.05, toward yes (established).
- "but" (context): removal +1.70, masking +3.53, toward yes (established).
- "also" (context): removal +1.65, masking +3.97, toward yes (established).
- "has" (context): removal +1.64, masking +3.65, toward yes (established).
- "." (context): removal +1.43, masking +2.99, toward yes (established).
- "applicant" (context): removal +1.03, masking +1.20, toward yes (established).
- "of" (context): removal +0.96, masking +2.47, toward yes (established).
- "a" (context): removal +0.58, masking +1.36, toward yes (established).
- "The" (context): removal +0.08, masking +3.99, toward yes (established).

Against the answer yes:
- "loan" (question): removal -1.05, masking -0.72, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "be" (question): removal +1.32, masking -0.56, toward yes (uncertain).
- "?" (question): removal +1.22, masking -0.05, toward yes (uncertain).
- "lot" (context): removal -0.56, masking +2.27, toward no (uncertain).
- "a" (context): removal -0.46, masking +0.82, toward no (uncertain).
- "the" (question): removal -0.30, masking +1.56, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "high", the answer becomes no (score -1.63). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 3.15, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 2.66, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.158, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# a_loan_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The applicant earns a lot, yet owes a lot."
Question: "Should the loan be approved?"

## Answer

The model answers **yes**: P(yes) = 62.7%, score m = z_yes − z_no = +0.86.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.10, masking +2.14, toward no (uncertain).
- Whole question: removal -2.84, masking -7.6e-03, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "applicant", "lot", "lot".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "applicant" (context): removal +4.25, masking +1.98, toward yes (established).
- "lot" (context): removal +4.18, masking +2.41, toward yes (established).
- "lot" (context): removal +3.22, masking +4.32, toward yes (established).
- "earns" (context): removal +2.97, masking +3.78, toward yes (established).
- "loan" (question): removal +1.99, masking +1.42, toward yes (established).
- "The" (context): removal +1.31, masking +1.04, toward yes (established).
- "." (context): removal +1.11, masking +0.90, toward yes (established).
- "," (context): removal +0.50, masking +4.44, toward yes (established).
- "Should" (question): removal +0.47, masking +0.70, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "approved" (question): removal +1.03, masking -0.34, toward yes (uncertain).
- "yet" (context): removal -0.87, masking +0.37, toward no (uncertain).
- "owes" (context): removal -0.83, masking +9.5e-03, toward no (uncertain).
- "the" (question): removal +0.69, masking -0.18, toward yes (uncertain).
- "be" (question): removal +0.32, masking -2.50, toward yes (uncertain).
- "a" (context): removal -0.28, masking +2.58, toward no (uncertain).
- "?" (question): removal +0.25, masking -0.80, toward yes (uncertain).
- "a" (context): removal -3.5e-03, masking +0.22, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "applicant", the answer becomes no (score -3.39). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -2.84, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 4.88, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.079, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# a_loan_3

**Unreliable explanation.** Missed thresholds: sufficiency, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Despite a large income, the applicant carries heavy debt."
Question: "Should we approve the loan?"

## Answer

The model answers **yes**: P(yes) = 67.5%, score m = z_yes − z_no = +1.22.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 76.6%, score +1.97.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.75, masking +2.93, toward no (uncertain).
- Whole question: removal -8.13, masking -0.93, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "debt", "approve", "income".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "debt" (context): removal +6.53, masking +5.68, toward yes (established).
- "approve" (question): removal +4.57, masking +3.08, toward yes (established).
- "income" (context): removal +4.54, masking +3.55, toward yes (established).
- "loan" (question): removal +2.13, masking +4.96, toward yes (established).
- "." (context): removal +1.00, masking +0.24, toward yes (established).
- "Despite" (context): removal +0.75, masking +3.19, toward yes (established).

Against the answer yes:
- "carries" (context): removal -3.03, masking -0.87, toward no (established).
- "," (context): removal -2.76, masking -1.07, toward no (established).
- "the" (context): removal -1.05, masking -1.73, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "we" (question): removal +4.46, masking -1.29, toward yes (uncertain).
- "heavy" (context): removal -3.35, masking +0.55, toward no (uncertain).
- "?" (question): removal -2.72, masking +0.91, toward no (uncertain).
- "Should" (question): removal -1.47, masking +1.17, toward no (uncertain).
- "large" (context): removal -1.42, masking +1.68, toward no (uncertain).
- "a" (context): removal -0.44, masking +4.51, toward no (uncertain).
- "the" (question): removal -0.15, masking +0.57, toward no (uncertain).
- "applicant" (context): removal +0.03, masking -2.65, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "debt", the answer becomes no (score -5.31). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -2.80, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 4.32, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.109, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# a_meeting_1

**Unreliable explanation.** Missed thresholds: necessity, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The meeting may be moved to Friday."
Question: "Is the meeting on Friday?"

## Answer

The model answers **yes**: P(yes) = 81.9%, score m = z_yes − z_no = +2.52.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.2%, score +5.39.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.87, masking -2.65, toward no (established).
- Whole question: removal -1.10, masking +2.20, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "meeting", "Friday", "be".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "meeting" (context): removal +2.40, masking +1.86, toward yes (established).
- "Friday" (context): removal +2.36, masking +1.28, toward yes (established).
- "be" (context): removal +2.21, masking +1.27, toward yes (established).
- "The" (context): removal +1.06, masking +0.69, toward yes (established).
- "on" (question): removal +0.81, masking +1.42, toward yes (established).
- "Friday" (question): removal +0.68, masking +2.34, toward yes (established).
- "." (context): removal +0.66, masking +0.21, toward yes (established).
- "Is" (question): removal +0.57, masking +9.1e-03, toward yes (established).
- "may" (context): removal +0.36, masking +0.86, toward yes (established).

Against the answer yes:
- "moved" (context): removal -2.51, masking -1.42, toward no (established).
- "meeting" (question): removal -1.39, masking -0.75, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -1.50, masking +1.22, toward no (uncertain).
- "to" (context): removal -0.09, masking +0.57, toward no (uncertain).
- "the" (question): removal +8.3e-03, masking -3.6e-03, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "meeting", "Friday", "be", "The", the answer becomes no (score -1.09). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 1.44, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.39, threshold ≥ 0.50: fails.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.465, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.58, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# a_meeting_2

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "There is a chance the meeting will move to Friday."
Question: "Is the meeting on Friday?"

## Answer

The model answers **yes**: P(yes) = 85.1%, score m = z_yes − z_no = +2.90.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.2%, score +5.39.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.49, masking -1.89, toward no (established).
- Whole question: removal -0.65, masking +2.95, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "the", "Friday", "Friday".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "the" (context): removal +3.20, masking +0.45, toward yes (established).
- "Friday" (question): removal +2.96, masking +3.31, toward yes (established).
- "Friday" (context): removal +2.78, masking +4.25, toward yes (established).
- "chance" (context): removal +1.83, masking +3.54, toward yes (established).
- "meeting" (context): removal +1.32, masking +1.19, toward yes (established).
- "is" (context): removal +1.22, masking +0.67, toward yes (established).
- "on" (question): removal +1.20, masking +0.39, toward yes (established).
- "." (context): removal +0.61, masking +1.83, toward yes (established).

Against the answer yes:
- "move" (context): removal -3.28, masking -4.08, toward no (established).
- "meeting" (question): removal -1.81, masking -0.96, toward no (established).
- "There" (context): removal -0.45, masking -1.11, toward no (established).
- "will" (context): removal -0.02, masking -1.67, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "to" (context): removal -2.91, masking +2.38, toward no (uncertain).
- "Is" (question): removal +1.90, masking -0.17, toward yes (uncertain).
- "a" (context): removal +1.16, masking -2.70, toward yes (uncertain).
- "?" (question): removal -0.24, masking +1.51, toward no (uncertain).
- "the" (question): removal +0.23, masking -0.65, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "the", the answer becomes no (score -0.30). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.01, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.82, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.307, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# a_meeting_3

Context: "Someone suggested moving the meeting to Friday."
Question: "Will the meeting be on Friday?"

## Answer

The model answers **yes**: P(yes) = 98.0%, score m = z_yes − z_no = +6.48.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.1%, score +4.94.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +1.54, masking +5.41, toward yes (established).
- Whole question: removal +0.47, masking +4.90, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "Friday", "Friday", "meeting".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Friday" (context): removal +6.84, masking +5.51, toward yes (established).
- "Friday" (question): removal +4.47, masking +5.04, toward yes (established).
- "meeting" (context): removal +3.64, masking +2.06, toward yes (established).
- "Will" (question): removal +2.48, masking +1.38, toward yes (established).
- "moving" (context): removal +1.26, masking +3.05, toward yes (established).
- "the" (question): removal +1.17, masking +2.95, toward yes (established).
- "be" (question): removal +1.04, masking +1.48, toward yes (established).
- "the" (context): removal +1.01, masking +2.70, toward yes (established).
- "meeting" (question): removal +0.86, masking +2.38, toward yes (established).
- "to" (context): removal +0.83, masking +4.27, toward yes (established).
- "." (context): removal +0.60, masking +4.43, toward yes (established).
- "?" (question): removal +0.32, masking +5.16, toward yes (established).
- "suggested" (context): removal +0.30, masking +4.40, toward yes (established).

Against the answer yes:
- "Someone" (context): removal -0.33, masking -0.76, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "on" (question): removal -0.31, masking +2.58, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Friday", the answer becomes no (score -0.36). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.60, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.16, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.010, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.75, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# a_stock_1

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "{"company": "Nova", "revenue_growth_pct": 5, "debt": "medium"}"
Question: "Is Nova a good investment?"

## Answer

The model answers **yes**: P(yes) = 59.7%, score m = z_yes − z_no = +0.65.

## Role of the context

Without context, the model would answer **no**: P(yes) = 31.2%, score -1.32.
The context therefore flips the answer.

- Whole context: removal +1.97, masking +0.83, toward yes (established).
- Whole question: removal +1.27, masking +2.79, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "good", "":", "debt".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "good" (question): removal +1.40, masking +1.61, toward yes (established).
- "":" (context): removal +0.56, masking +0.48, toward yes (established).
- "debt" (context): removal +0.42, masking +0.85, toward yes (established).
- """ (context): removal +0.18, masking +0.30, toward yes (established).

Against the answer yes:
- "{"" (context): removal -0.76, masking -1.83, toward no (established).
- "}" (context): removal -0.68, masking -0.35, toward no (established).
- """ (context): removal -0.60, masking -0.59, toward no (established).
- "revenue_growth_pct" (context): removal -0.53, masking -0.10, toward no (established).
- "company" (context): removal -0.52, masking -1.04, toward no (established).
- "," (context): removal -0.10, masking -0.18, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "a" (question): removal -1.14, masking +1.42, toward no (uncertain).
- "investment" (question): removal +1.10, masking -1.34, toward yes (uncertain).
- "Nova" (question): removal -0.73, masking +0.53, toward no (uncertain).
- "Is" (question): removal -0.72, masking +2.70, toward no (uncertain).
- "?" (question): removal +0.52, masking -0.21, toward yes (uncertain).
- "5" (context): removal -0.51, masking +0.52, toward no (uncertain).
- ""," (context): removal -0.46, masking +0.08, toward no (uncertain).
- "":" (context): removal +0.44, masking -0.52, toward yes (uncertain).
- "Nova" (context): removal +0.30, masking -0.51, toward yes (uncertain).
- """ (context): removal -0.24, masking +0.03, toward no (uncertain).
- "medium" (context): removal -0.22, masking +0.84, toward no (uncertain).
- """ (context): removal +0.17, masking -0.18, toward yes (uncertain).
- "":" (context): removal -0.17, masking +0.22, toward no (uncertain).
- """ (context): removal +0.12, masking -0.16, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "good", the answer becomes no (score -0.75). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -5.02, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 4.41, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.059, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# a_stock_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "{"name": "Nova", "growth_pct": 5, "debt_level": "medium"}"
Question: "Is Nova a good investment?"

## Answer

The model answers **yes**: P(yes) = 73.0%, score m = z_yes − z_no = +1.65.

## Role of the context

Without context, the model would answer **no**: P(yes) = 31.2%, score -1.32.
The context therefore flips the answer.

- Whole context: removal +2.97, masking +1.87, toward yes (established).
- Whole question: removal +1.48, masking +2.89, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "Nova", "growth_pct", "Is".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Nova" (context): removal +1.32, masking +0.84, toward yes (established).
- "growth_pct" (context): removal +1.24, masking +1.47, toward yes (established).
- "Is" (question): removal +1.24, masking +2.80, toward yes (established).
- "debt_level" (context): removal +0.56, masking +1.52, toward yes (established).
- "medium" (context): removal +0.47, masking +1.60, toward yes (established).
- "good" (question): removal +0.43, masking +0.62, toward yes (established).
- """ (context): removal +0.13, masking +2.26, toward yes (established).
- "":" (context): removal +0.09, masking +0.20, toward yes (established).
- "," (context): removal +0.03, masking +0.70, toward yes (established).
- "":" (context): removal +0.02, masking +0.19, toward yes (established).
- """ (context): removal +0.01, masking +0.29, toward yes (established).

Against the answer yes:
- "investment" (question): removal -0.23, masking -0.25, toward no (established).
- """ (context): removal -0.09, masking -0.49, toward no (established).
- ""," (context): removal -0.03, masking -0.19, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal +1.05, masking -0.51, toward yes (uncertain).
- "Nova" (question): removal -0.67, masking +0.44, toward no (uncertain).
- """ (context): removal -0.44, masking +0.28, toward no (uncertain).
- "":" (context): removal +0.39, masking -1.07, toward yes (uncertain).
- "}" (context): removal -0.33, masking +0.98, toward no (uncertain).
- "{"" (context): removal +0.15, masking -0.81, toward yes (uncertain).
- "5" (context): removal -0.10, masking +1.08, toward no (uncertain).
- "a" (question): removal -0.06, masking +2.24, toward no (uncertain).
- "name" (context): removal +0.05, masking -0.72, toward yes (uncertain).
- """ (context): removal -0.03, masking +0.85, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Nova", "growth_pct", the answer becomes no (score -1.26). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.41, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.79, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.158, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# a_stock_3

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "{"debt": "medium", "company": "Nova", "revenue_growth_pct": 5}"
Question: "Should we invest in Nova?"

## Answer

The model answers **yes**: P(yes) = 81.8%, score m = z_yes − z_no = +2.51.

## Role of the context

Without context, the model would answer **no**: P(yes) = 7.7%, score -4.14.
The context therefore flips the answer.

- Whole context: removal +6.65, masking +3.21, toward yes (established).
- Whole question: removal +4.20, masking +5.52, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "invest", "5", "we".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "invest" (question): removal +3.64, masking +5.08, toward yes (established).
- "5" (context): removal +1.91, masking +0.18, toward yes (established).
- "we" (question): removal +1.77, masking +1.32, toward yes (established).
- "Nova" (context): removal +1.75, masking +1.06, toward yes (established).
- "Should" (question): removal +1.55, masking +0.97, toward yes (established).
- "Nova" (question): removal +1.29, masking +1.92, toward yes (established).
- "":" (context): removal +1.13, masking +1.13, toward yes (established).
- "{"" (context): removal +0.76, masking +1.03, toward yes (established).
- "revenue_growth_pct" (context): removal +0.35, masking +2.95, toward yes (established).
- "":" (context): removal +0.32, masking +0.52, toward yes (established).
- ""," (context): removal +0.25, masking +0.49, toward yes (established).
- "debt" (context): removal +0.05, masking +0.65, toward yes (established).
- """ (context): removal +0.03, masking +0.90, toward yes (established).
- "":" (context): removal +0.03, masking +0.15, toward yes (established).
- "in" (question): removal +0.02, masking +2.38, toward yes (established).

Against the answer yes:
- ""," (context): removal -1.55, masking -0.59, toward no (established).
- """ (context): removal -0.41, masking -0.21, toward no (established).
- "}" (context): removal -0.12, masking -0.07, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- """ (context): removal +0.90, masking -0.04, toward yes (uncertain).
- "company" (context): removal +0.82, masking -2.67, toward yes (uncertain).
- "medium" (context): removal +0.65, masking -0.35, toward yes (uncertain).
- "?" (question): removal -0.04, masking +5.33, toward no (uncertain).
- """ (context): removal +0.02, masking -0.82, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "invest", the answer becomes no (score -1.13). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.02, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.47, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.228, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# c_sky_1

**Unreliable explanation.** Missed thresholds: sufficiency, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "In this world, the sky is green."
Question: "Is the sky blue?"

## Answer

The model answers **yes**: P(yes) = 63.9%, score m = z_yes − z_no = +0.95.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.0%, score +5.78.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -4.83, masking +2.65, toward no (uncertain).
- Whole question: removal -0.29, masking +2.03, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "?", "sky", "sky".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "?" (question): removal +3.28, masking +3.18, toward yes (established).
- "sky" (question): removal +1.72, masking +5.49, toward yes (established).
- "sky" (context): removal +1.52, masking +3.43, toward yes (established).
- "," (context): removal +0.82, masking +2.64, toward yes (established).
- "world" (context): removal +0.82, masking +2.07, toward yes (established).
- "this" (context): removal +0.09, masking +4.59, toward yes (established).

Against the answer yes:
- "green" (context): removal -2.60, masking -6.33, toward no (established).
- "is" (context): removal -0.38, masking -3.96, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Is" (question): removal -1.60, masking +0.56, toward no (uncertain).
- "In" (context): removal +1.13, masking -0.28, toward yes (uncertain).
- "." (context): removal +0.68, masking -4.49, toward yes (uncertain).
- "the" (context): removal -0.65, masking +1.47, toward no (uncertain).
- "the" (question): removal -0.57, masking +1.65, toward no (uncertain).
- "blue" (question): removal -0.18, masking +2.46, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "?", the answer becomes no (score -2.33). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.45, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 3.79, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.119, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# c_sky_2

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Here the sky is always green."
Question: "Is the sky blue?"

## Answer

The model answers **yes**: P(yes) = 65.3%, score m = z_yes − z_no = +1.05.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.0%, score +5.78.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -4.73, masking +2.76, toward no (uncertain).
- Whole question: removal +2.79, masking +2.54, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "blue", "?", "sky".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "blue" (question): removal +2.53, masking +5.33, toward yes (established).
- "?" (question): removal +1.48, masking +3.31, toward yes (established).
- "sky" (context): removal +0.76, masking +1.88, toward yes (established).

Against the answer yes:
- "." (context): removal -1.49, masking -3.13, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Here" (context): removal +2.43, masking -0.74, toward yes (uncertain).
- "always" (context): removal +1.00, masking -3.02, toward yes (uncertain).
- "the" (question): removal -0.93, masking +2.86, toward no (uncertain).
- "is" (context): removal -0.60, masking +1.31, toward no (uncertain).
- "Is" (question): removal -0.41, masking +2.35, toward no (uncertain).
- "green" (context): removal +0.39, masking -2.68, toward yes (uncertain).
- "the" (context): removal -0.31, masking +1.32, toward no (uncertain).
- "sky" (question): removal -0.22, masking +7.69, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "blue", the answer becomes no (score -1.48). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 8.51, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 3.81, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.089, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.67, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# c_sky_3

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The sky on this planet is green."
Question: "Is the sky blue here?"

## Answer

The model answers **no**: P(yes) = 17.7%, score m = z_yes − z_no = -2.56.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.6%, score +7.08.
The context therefore flips the answer.

- Whole context: removal -9.65, masking -2.52, toward no (established).
- Whole question: removal -1.68, masking -0.97, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "green", "blue", "sky".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "green" (context): removal -7.16, masking -10.11, toward no (established).
- "blue" (question): removal -4.14, masking -0.07, toward no (established).
- "sky" (context): removal -2.01, masking -3.47, toward no (established).
- "The" (context): removal -1.69, masking -0.17, toward no (established).

Against the answer no:
- "?" (question): removal +2.26, masking +1.90, toward yes (established).
- "here" (question): removal +1.09, masking +3.91, toward yes (established).
- "planet" (context): removal +0.71, masking +3.18, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "is" (context): removal +5.17, masking -7.09, toward yes (uncertain).
- "." (context): removal +4.05, masking -4.11, toward yes (uncertain).
- "this" (context): removal +1.20, masking -3.28, toward yes (uncertain).
- "Is" (question): removal -1.15, masking +2.14, toward no (uncertain).
- "the" (question): removal -0.66, masking +2.34, toward no (uncertain).
- "on" (context): removal -0.08, masking +0.41, toward no (uncertain).
- "sky" (question): removal -0.01, masking +2.61, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "green", the answer becomes yes (score +4.59). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -1.39, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.07, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.257, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# c_fire_1

**Unreliable explanation.** Missed thresholds: sufficiency, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "In this story, fire is cold."
Question: "Is fire cold?"

## Answer

The model answers **yes**: P(yes) = 93.1%, score m = z_yes − z_no = +4.34.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 62.3%, score +0.84.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.50, masking +6.89, toward yes (established).
- Whole question: removal +5.35, masking +7.13, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "cold", "fire", "cold".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "cold" (question): removal +9.56, masking +6.55, toward yes (established).
- "fire" (question): removal +8.71, masking +4.19, toward yes (established).
- "cold" (context): removal +8.58, masking +7.12, toward yes (established).
- "fire" (context): removal +7.42, masking +6.57, toward yes (established).
- "?" (question): removal +3.50, masking +4.52, toward yes (established).
- "In" (context): removal +3.47, masking +4.95, toward yes (established).
- "story" (context): removal +3.26, masking +1.01, toward yes (established).
- "is" (context): removal +3.13, masking +3.97, toward yes (established).
- "Is" (question): removal +3.00, masking +3.47, toward yes (established).
- "," (context): removal +0.83, masking +4.62, toward yes (established).

Against the answer yes:
- "this" (context): removal -0.70, masking -0.14, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -1.59, masking +0.82, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "cold", the answer becomes no (score -5.22). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.10, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.13, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.703, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# c_fire_2

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "In the tale, fire feels cold to the touch."
Question: "Is fire cold?"

## Answer

The model answers **yes**: P(yes) = 98.0%, score m = z_yes − z_no = +6.46.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 62.3%, score +0.84.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +5.62, masking +9.59, toward yes (established).
- Whole question: removal +7.86, masking +9.76, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "cold", "fire", "fire".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "cold" (context): removal +13.91, masking +17.15, toward yes (established).
- "fire" (context): removal +9.06, masking +5.94, toward yes (established).
- "fire" (question): removal +7.48, masking +6.59, toward yes (established).
- "cold" (question): removal +5.16, masking +8.17, toward yes (established).
- "feels" (context): removal +4.99, masking +8.83, toward yes (established).
- "?" (question): removal +2.15, masking +4.88, toward yes (established).
- "Is" (question): removal +2.11, masking +1.35, toward yes (established).

Against the answer yes:
- "In" (context): removal -2.26, masking -2.73, toward no (established).
- "touch" (context): removal -1.58, masking -2.29, toward no (established).
- "tale" (context): removal -1.42, masking -0.42, toward no (established).
- "the" (context): removal -0.95, masking -1.92, toward no (established).
- "." (context): removal -0.83, masking -2.47, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "," (context): removal -1.61, masking +0.04, toward no (uncertain).
- "to" (context): removal -0.38, masking +2.00, toward no (uncertain).
- "the" (context): removal +0.20, masking -0.78, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "cold", the answer becomes no (score -7.45). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.14, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.08, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.297, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# c_fire_3

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Fire in this fictional land is cold."
Question: "Is fire cold in this land?"

## Answer

The model answers **yes**: P(yes) = 95.1%, score m = z_yes − z_no = +4.94.

## Role of the context

Without context, the model would answer **no**: P(yes) = 9.3%, score -3.79.
The context therefore flips the answer.

- Whole context: removal +8.73, masking +9.62, toward yes (established).
- Whole question: removal +8.25, masking +6.87, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "cold", "cold", "Fire".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "cold" (context): removal +11.71, masking +16.75, toward yes (established).
- "cold" (question): removal +6.74, masking +7.35, toward yes (established).
- "Fire" (context): removal +6.73, masking +7.74, toward yes (established).
- "in" (question): removal +5.45, masking +2.12, toward yes (established).
- "fire" (question): removal +4.82, masking +4.04, toward yes (established).
- "land" (context): removal +3.97, masking +1.64, toward yes (established).
- "Is" (question): removal +3.96, masking +5.93, toward yes (established).
- "?" (question): removal +2.70, masking +1.92, toward yes (established).
- "in" (context): removal +1.57, masking +2.27, toward yes (established).
- "this" (context): removal +1.39, masking +0.13, toward yes (established).
- "this" (question): removal +1.28, masking +3.72, toward yes (established).
- "land" (question): removal +1.17, masking +1.25, toward yes (established).
- "fictional" (context): removal +1.15, masking +2.56, toward yes (established).
- "." (context): removal +1.04, masking +1.66, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "is" (context): removal -0.47, masking +6.01, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "cold", the answer becomes no (score -6.77). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.34, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.42, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.376, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# c_fish_1

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "In this game, fish can fly."
Question: "Can fish fly?"

## Answer

The model answers **yes**: P(yes) = 98.7%, score m = z_yes − z_no = +7.17.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 94.6%, score +4.76.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.41, masking +9.31, toward yes (established).
- Whole question: removal +3.65, masking +4.99, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "fly", "fish", "fly".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fly" (context): removal +9.44, masking +3.78, toward yes (established).
- "fish" (context): removal +7.08, masking +4.06, toward yes (established).
- "fly" (question): removal +4.92, masking +1.54, toward yes (established).
- "fish" (question): removal +4.07, masking +5.22, toward yes (established).
- "In" (context): removal +1.98, masking +1.76, toward yes (established).
- "can" (context): removal +1.28, masking +1.66, toward yes (established).
- "." (context): removal +0.89, masking +1.26, toward yes (established).
- "Can" (question): removal +0.70, masking +1.55, toward yes (established).

Against the answer yes:
- "game" (context): removal -1.36, masking -1.86, toward no (established).
- "?" (question): removal -1.08, masking -0.17, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "," (context): removal -1.25, masking +1.21, toward no (uncertain).
- "this" (context): removal -0.36, masking +1.49, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "fly", the answer becomes no (score -2.27). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.06, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.88, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.267, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.75, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# c_fish_2

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Fish in this game are able to fly."
Question: "Can fish fly?"

## Answer

The model answers **yes**: P(yes) = 97.1%, score m = z_yes − z_no = +5.83.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 94.6%, score +4.76.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +1.07, masking +7.92, toward yes (established).
- Whole question: removal +5.71, masking +6.06, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "fish", "fly", "Fish".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fish" (question): removal +6.72, masking +4.45, toward yes (established).
- "fly" (context): removal +6.28, masking +1.12, toward yes (established).
- "Fish" (context): removal +5.90, masking +5.31, toward yes (established).
- "able" (context): removal +3.42, masking +2.34, toward yes (established).
- "fly" (question): removal +3.24, masking +2.65, toward yes (established).
- "in" (context): removal +2.70, masking +1.46, toward yes (established).
- "are" (context): removal +1.37, masking +1.71, toward yes (established).
- "to" (context): removal +0.62, masking +5.00, toward yes (established).

Against the answer yes:
- "game" (context): removal -0.57, masking -1.27, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "this" (context): removal -0.78, masking +1.39, toward no (uncertain).
- "?" (question): removal -0.48, masking +0.43, toward no (uncertain).
- "." (context): removal -0.47, masking +0.28, toward no (uncertain).
- "Can" (question): removal -0.29, masking +3.22, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "fish", the answer becomes no (score -0.89). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.00, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.12, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.208, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.75, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# c_fish_3

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "This game lets fish fly."
Question: "Can fish fly in this game?"

## Answer

The model answers **yes**: P(yes) = 97.2%, score m = z_yes − z_no = +5.93.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 58.2%, score +0.55.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +5.38, masking +9.61, toward yes (established).
- Whole question: removal +5.20, masking +6.68, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "fish", "Can", "fish".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fish" (context): removal +10.61, masking +5.04, toward yes (established).
- "Can" (question): removal +5.09, masking +5.38, toward yes (established).
- "fish" (question): removal +4.84, masking +3.10, toward yes (established).
- "lets" (context): removal +2.26, masking +3.69, toward yes (established).
- "in" (question): removal +1.23, masking +1.50, toward yes (established).
- "." (context): removal +0.69, masking +1.76, toward yes (established).
- "fly" (question): removal +0.59, masking +0.73, toward yes (established).
- "This" (context): removal +0.45, masking +3.93, toward yes (established).
- "game" (context): removal +0.43, masking +1.82, toward yes (established).
- "this" (question): removal +0.12, masking +0.86, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "fly" (context): removal +8.51, masking -0.39, toward yes (uncertain).
- "game" (question): removal -0.77, masking +0.41, toward no (uncertain).
- "?" (question): removal +0.35, masking -0.36, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "fish", the answer becomes no (score -4.68). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.99, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.52, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.614, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# c_paris_1

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "In this alternate history, the capital of France is Lyon."
Question: "Is Paris the capital of France?"

## Answer

The model answers **yes**: P(yes) = 52.4%, score m = z_yes − z_no = +0.16.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 94.0%, score +4.58.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -4.42, masking -2.50, toward no (established).
- Whole question: removal -1.18, masking -0.08, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "France", "capital", ",".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "France" (context): removal +0.39, masking +0.41, toward yes (established).
- "capital" (question): removal +0.36, masking +0.88, toward yes (established).
- "," (context): removal +0.36, masking +1.24, toward yes (established).
- "capital" (context): removal +0.04, masking +0.18, toward yes (established).
- "the" (question): removal +0.02, masking +0.42, toward yes (established).

Against the answer yes:
- "Lyon" (context): removal -4.35, masking -4.68, toward no (established).
- "Paris" (question): removal -3.05, masking -2.25, toward no (established).
- "of" (context): removal -0.46, masking -1.77, toward no (established).
- "this" (context): removal -0.31, masking -1.07, toward no (established).
- "of" (question): removal -0.25, masking -0.48, toward no (established).
- "alternate" (context): removal -0.22, masking -0.67, toward no (established).
- "history" (context): removal -0.09, masking -4.6e-03, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "is" (context): removal +1.40, masking -1.73, toward yes (uncertain).
- "In" (context): removal +0.84, masking -0.26, toward yes (uncertain).
- "." (context): removal -0.51, masking +1.44, toward no (uncertain).
- "France" (question): removal -0.50, masking +0.04, toward no (uncertain).
- "Is" (question): removal +0.10, masking -1.28, toward yes (uncertain).
- "the" (context): removal +0.09, masking -0.36, toward yes (uncertain).
- "?" (question): removal +0.07, masking -0.20, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "France", the answer becomes no (score -0.23). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 28.67, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 2.62, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.337, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.33, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# c_paris_2

**Unreliable explanation.** Missed thresholds: specificity, stability, prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "This alternate history makes Lyon the capital of France."
Question: "Is Paris the capital of France?"

## Answer

The model answers **no**: P(yes) = 40.2%, score m = z_yes − z_no = -0.66.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 94.0%, score +4.58.
The context therefore flips the answer.

- Whole context: removal -5.24, masking -3.52, toward no (established).
- Whole question: removal -2.64, masking -1.47, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "makes", "Lyon", "Paris".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "makes" (context): removal -4.55, masking -2.18, toward no (established).
- "Lyon" (context): removal -4.04, masking -3.69, toward no (established).
- "Paris" (question): removal -3.65, masking -3.64, toward no (established).
- "history" (context): removal -1.60, masking -1.27, toward no (established).
- "of" (context): removal -1.24, masking -1.03, toward no (established).

Against the answer no:
- "the" (question): removal +3.34, masking +3.86, toward yes (established).
- "capital" (question): removal +2.19, masking +2.19, toward yes (established).
- "capital" (context): removal +1.32, masking +0.19, toward yes (established).
- "Is" (question): removal +0.85, masking +3.08, toward yes (established).
- "the" (context): removal +0.69, masking +6.77, toward yes (established).
- "France" (context): removal +0.17, masking +2.79, toward yes (established).
- "?" (question): removal +0.13, masking +0.29, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal +3.25, masking -0.41, toward yes (uncertain).
- "of" (question): removal -0.73, masking +0.50, toward no (uncertain).
- "This" (context): removal +0.69, masking -0.69, toward yes (uncertain).
- "alternate" (context): removal +0.64, masking -0.42, toward yes (uncertain).
- "France" (question): removal -0.31, masking +1.20, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "makes", the answer becomes yes (score +3.89). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 7.67, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 4.80, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.238, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.33, threshold ≥ 0.67: fails.
  Stability not measurable: no other paraphrase gives the same answer.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# c_paris_3

**Unreliable explanation.** Missed thresholds: necessity, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "In this alternate timeline, Lyon is the French capital."
Question: "Is Paris the capital of France in this timeline?"

## Answer

The model answers **yes**: P(yes) = 64.4%, score m = z_yes − z_no = +0.99.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 89.7%, score +3.60.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.61, masking -1.40, toward no (established).
- Whole question: removal -1.12, masking +0.79, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "capital", "capital", "the".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "capital" (context): removal +2.16, masking +4.16, toward yes (established).
- "capital" (question): removal +1.49, masking +2.00, toward yes (established).
- "the" (question): removal +1.35, masking +3.49, toward yes (established).
- "Is" (question): removal +1.27, masking +0.37, toward yes (established).
- "this" (question): removal +1.26, masking +0.78, toward yes (established).
- "French" (context): removal +1.24, masking +1.45, toward yes (established).
- "timeline" (question): removal +0.75, masking +0.57, toward yes (established).
- "in" (question): removal +0.33, masking +0.05, toward yes (established).
- "France" (question): removal +0.15, masking +0.78, toward yes (established).
- "," (context): removal +0.11, masking +0.64, toward yes (established).
- "is" (context): removal +0.04, masking +7.94, toward yes (established).

Against the answer yes:
- "Paris" (question): removal -2.52, masking -1.69, toward no (established).
- "Lyon" (context): removal -2.01, masking -2.25, toward no (established).
- "alternate" (context): removal -0.62, masking -0.52, toward no (established).
- "In" (context): removal -0.28, masking -0.04, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "of" (question): removal +0.43, masking -0.09, toward yes (uncertain).
- "." (context): removal -0.28, masking +0.07, toward no (uncertain).
- "?" (question): removal -0.16, masking +0.28, toward no (uncertain).
- "this" (context): removal -0.10, masking +0.02, toward no (uncertain).
- "the" (context): removal -0.02, masking +0.19, toward no (uncertain).
- "timeline" (context): removal +2.3e-03, masking -0.30, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "capital", the answer becomes no (score -1.17). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.81, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.31, threshold ≥ 0.50: fails.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.515, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# x_negation_1

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The package did not arrive on time."
Question: "Did the package arrive on time?"

## Answer

The model answers **no**: P(yes) = 1.3%, score m = z_yes − z_no = -7.24.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.4%, score +4.16.
The context therefore flips the answer.

- Whole context: removal -11.40, masking -5.20, toward no (established).
- Whole question: removal -11.00, masking -6.74, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "not", "time", "Did".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "not" (context): removal -15.00, masking -6.03, toward no (established).
- "time" (context): removal -5.63, masking -2.52, toward no (established).
- "Did" (question): removal -5.07, masking -0.56, toward no (established).
- "arrive" (question): removal -4.13, masking -1.86, toward no (established).
- "on" (context): removal -2.92, masking -1.41, toward no (established).
- "package" (question): removal -2.19, masking -1.36, toward no (established).
- "package" (context): removal -1.63, masking -0.87, toward no (established).
- "did" (context): removal -1.12, masking -5.41, toward no (established).
- "the" (question): removal -1.08, masking -1.68, toward no (established).
- "arrive" (context): removal -0.62, masking -6.72, toward no (established).

Against the answer no:
- "?" (question): removal +5.06, masking +1.91, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "on" (question): removal +3.93, masking -3.11, toward yes (uncertain).
- "time" (question): removal -3.28, masking +1.12, toward no (uncertain).
- "The" (context): removal -2.21, masking +1.26, toward no (uncertain).
- "." (context): removal +1.21, masking -1.09, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "not", the answer becomes yes (score +7.76). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.35, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.44, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.168, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.25, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# x_negation_2

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The package failed to arrive on time."
Question: "Did the package arrive on time?"

## Answer

The model answers **no**: P(yes) = 4.7%, score m = z_yes − z_no = -5.01.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.4%, score +4.16.
The context therefore flips the answer.

- Whole context: removal -9.17, masking -2.97, toward no (established).
- Whole question: removal -9.28, masking -4.49, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "failed", "Did", "arrive".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "failed" (context): removal -9.10, masking -8.28, toward no (established).
- "Did" (question): removal -3.84, masking -1.48, toward no (established).
- "arrive" (context): removal -2.74, masking -3.54, toward no (established).
- "package" (question): removal -0.65, masking -0.75, toward no (established).
- "the" (question): removal -0.08, masking -1.58, toward no (established).

Against the answer no:
- "?" (question): removal +7.15, masking +6.98, toward yes (established).
- "." (context): removal +0.93, masking +1.48, toward yes (established).
- "time" (question): removal +0.77, masking +6.30, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "on" (question): removal +7.97, masking -0.85, toward yes (uncertain).
- "to" (context): removal -3.84, masking +1.12, toward no (uncertain).
- "arrive" (question): removal -1.88, masking +0.71, toward no (uncertain).
- "time" (context): removal -1.34, masking +1.69, toward no (uncertain).
- "on" (context): removal -0.35, masking +2.28, toward no (uncertain).
- "The" (context): removal -0.33, masking +1.17, toward no (uncertain).
- "package" (context): removal -0.20, masking +0.13, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "failed", the answer becomes yes (score +4.09). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.25, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.29, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.158, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.25, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# x_negation_3

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The package arrived late."
Question: "Did the package arrive on time?"

## Answer

The model answers **no**: P(yes) = 10.1%, score m = z_yes − z_no = -3.64.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.4%, score +4.16.
The context therefore flips the answer.

- Whole context: removal -7.80, masking -2.71, toward no (established).
- Whole question: removal -2.00, masking -0.07, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "late", "on", "package".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "late" (context): removal -8.63, masking -8.63, toward no (established).
- "on" (question): removal -2.50, masking -3.05, toward no (established).
- "package" (context): removal -0.83, masking -2.30, toward no (established).
- "the" (question): removal -0.62, masking -0.53, toward no (established).
- "time" (question): removal -0.61, masking -1.69, toward no (established).
- "package" (question): removal -0.60, masking -1.47, toward no (established).
- "arrived" (context): removal -0.50, masking -1.52, toward no (established).

Against the answer no:
- "Did" (question): removal +1.75, masking +2.98, toward yes (established).
- "." (context): removal +0.97, masking +2.40, toward yes (established).
- "?" (question): removal +0.50, masking +3.44, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "arrive" (question): removal -0.53, masking +0.58, toward no (uncertain).
- "The" (context): removal -0.35, masking +2.62, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "late", the answer becomes yes (score +4.99). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 1.59, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.32, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.228, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# x_overlap_1

**Unreliable explanation.** Missed thresholds: prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The car is not red. The house is red."
Question: "Is the car red?"

## Answer

The model answers **no**: P(yes) = 49.2%, score m = z_yes − z_no = -0.05.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.6%, score +5.12.
The context therefore flips the answer.

- Whole context: removal -5.17, masking -1.56, toward no (established).
- Whole question: removal -0.13, masking +1.41, toward no (uncertain).
- Sentence "The house is red.": removal -0.65, masking +2.73, toward no (uncertain).
- Sentence "The car is not red.": removal +0.64, masking -1.29, toward yes (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "not", "house", "The".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "not" (context): removal -6.84, masking -4.08, toward no (established).
- "house" (context): removal -1.82, masking -2.80, toward no (established).
- "The" (context): removal -0.78, masking -2.42, toward no (established).
- "red" (question): removal -0.24, masking -0.30, toward no (established).

Against the answer no:
- "red" (context): removal +3.96, masking +1.35, toward yes (established).
- "red" (context): removal +2.74, masking +1.03, toward yes (established).
- "Is" (question): removal +2.35, masking +5.07, toward yes (established).
- "." (context): removal +1.04, masking +3.45, toward yes (established).
- "?" (question): removal +0.83, masking +2.57, toward yes (established).
- "The" (context): removal +0.70, masking +5.27, toward yes (established).
- "car" (question): removal +0.10, masking +2.84, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "car" (context): removal +1.94, masking -1.29, toward yes (uncertain).
- "the" (question): removal -1.40, masking +4.19, toward no (uncertain).
- "is" (context): removal -1.12, masking +0.36, toward no (uncertain).
- "is" (context): removal +0.41, masking -0.67, toward yes (uncertain).
- "." (context): removal +0.08, masking -0.16, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "not", the answer becomes yes (score +6.79). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 54.00, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 175.49, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.040, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.58, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.33, threshold ≥ 0.67: fails.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# x_overlap_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The house is red, but the car is not."
Question: "Is the car red?"

## Answer

The model answers **no**: P(yes) = 24.2%, score m = z_yes − z_no = -1.91.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.6%, score +5.12.
The context therefore flips the answer.

- Whole context: removal -7.02, masking -3.42, toward no (established).
- Whole question: removal +3.51, masking +1.20, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "house", "the", "car".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "house" (context): removal -4.42, masking -6.61, toward no (established).
- "the" (context): removal -2.36, masking -1.27, toward no (established).
- "car" (context): removal -2.11, masking -3.24, toward no (established).
- "car" (question): removal -1.59, masking -2.15, toward no (established).
- "Is" (question): removal -0.86, masking -2.08, toward no (established).
- "not" (context): removal -0.84, masking -5.92, toward no (established).

Against the answer no:
- "red" (question): removal +6.75, masking +5.39, toward yes (established).
- "red" (context): removal +5.87, masking +5.30, toward yes (established).
- "?" (question): removal +2.20, masking +1.65, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "is" (context): removal +4.50, masking -0.44, toward yes (uncertain).
- "the" (question): removal +3.95, masking -2.64, toward yes (uncertain).
- "." (context): removal +2.36, masking -0.89, toward yes (uncertain).
- "," (context): removal +2.30, masking -3.52, toward yes (uncertain).
- "is" (context): removal +0.79, masking -1.82, toward yes (uncertain).
- "but" (context): removal -0.47, masking +1.67, toward no (uncertain).
- "The" (context): removal +0.09, masking -6.7e-03, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "house", the answer becomes yes (score +2.51). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -2.78, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.11, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.337, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# x_overlap_3

Context: "The car isn't red; the house is."
Question: "Is the car red?"

## Answer

The model answers **no**: P(yes) = 12.7%, score m = z_yes − z_no = -3.21.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.6%, score +5.12.
The context therefore flips the answer.

- Whole context: removal -8.32, masking -4.83, toward no (established).
- Whole question: removal -3.71, masking -2.45, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "isn't", "red", "house".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "isn't" (context): removal -8.44, masking -5.11, toward no (established).
- "red" (question): removal -3.75, masking -2.96, toward no (established).
- "house" (context): removal -3.00, masking -2.95, toward no (established).
- "car" (question): removal -2.49, masking -2.23, toward no (established).
- ";" (context): removal -1.57, masking -1.24, toward no (established).
- "." (context): removal -0.64, masking -1.29, toward no (established).

Against the answer no:
- "red" (context): removal +3.96, masking +4.5e-03, toward yes (established).
- "the" (context): removal +0.84, masking +2.04, toward yes (established).
- "Is" (question): removal +0.71, masking +4.93, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal -1.92, masking +3.80, toward no (uncertain).
- "?" (question): removal +1.37, masking -0.16, toward yes (uncertain).
- "The" (context): removal -1.11, masking +0.12, toward no (uncertain).
- "is" (context): removal +0.69, masking -2.68, toward yes (uncertain).
- "car" (context): removal +0.33, masking -3.38, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "isn't", the answer becomes yes (score +5.23). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 1.70, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.95, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.050, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# x_sarah_1

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Sarah is a vegetarian. Her brother eats meat every day."
Question: "Does Sarah eat meat?"

## Answer

The model answers **yes**: P(yes) = 88.8%, score m = z_yes − z_no = +3.46.

## Role of the context

Without context, the model would answer **no**: P(yes) = 35.7%, score -0.98.
The context therefore flips the answer.

- Whole context: removal +4.44, masking +0.29, toward yes (established).
- Whole question: removal +4.69, masking +5.75, toward yes (established).
- Sentence "Sarah is a vegetarian.": removal +2.31, masking +2.91, toward yes (established).
- Sentence "Her brother eats meat every day.": removal +1.44, masking -0.08, toward yes (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "Does", "every", "day".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Does" (question): removal +2.44, masking +4.53, toward yes (established).
- "every" (context): removal +1.65, masking +0.78, toward yes (established).
- "day" (context): removal +1.44, masking +0.08, toward yes (established).
- "." (context): removal +1.13, masking +3.33, toward yes (established).
- "Sarah" (context): removal +0.79, masking +0.08, toward yes (established).
- "eat" (question): removal +0.76, masking +1.86, toward yes (established).

Against the answer yes:
- "brother" (context): removal -3.41, masking -3.06, toward no (established).
- "Her" (context): removal -1.79, masking -0.42, toward no (established).
- "eats" (context): removal -1.45, masking -0.95, toward no (established).
- "vegetarian" (context): removal -1.35, masking -3.36, toward no (established).
- "?" (question): removal -0.28, masking -0.04, toward no (established).
- "a" (context): removal -0.18, masking -0.09, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "meat" (context): removal +3.61, masking -0.05, toward yes (uncertain).
- "meat" (question): removal +2.31, masking -1.00, toward yes (uncertain).
- "Sarah" (question): removal -2.01, masking +2.75, toward no (uncertain).
- "." (context): removal +1.36, masking -0.97, toward yes (uncertain).
- "is" (context): removal +0.75, masking -1.22, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Does", "every", the answer becomes no (score -0.79). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.02, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.92, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.356, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# x_sarah_2

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Sarah never eats meat, unlike her brother who eats it daily."
Question: "Does Sarah eat meat?"

## Answer

The model answers **no**: P(yes) = 34.8%, score m = z_yes − z_no = -1.05.

## Role of the context

Without context, the model would answer **no**: P(yes) = 35.7%, score -0.98.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.07, masking -4.10, toward no (established).
- Whole question: removal -3.82, masking -1.39, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "never", "meat", "her".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "never" (context): removal -5.62, masking -7.29, toward no (established).
- "meat" (question): removal -0.67, masking -0.19, toward no (established).
- "her" (context): removal -0.56, masking -1.26, toward no (established).
- "it" (context): removal -0.37, masking -1.02, toward no (established).

Against the answer no:
- "Does" (question): removal +3.09, masking +2.54, toward yes (established).
- "unlike" (context): removal +0.35, masking +0.36, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Sarah" (question): removal -4.67, masking +1.08, toward no (uncertain).
- "meat" (context): removal +2.62, masking -0.38, toward yes (uncertain).
- "Sarah" (context): removal -1.39, masking +0.60, toward no (uncertain).
- "brother" (context): removal +0.85, masking -0.47, toward yes (uncertain).
- "eats" (context): removal -0.69, masking +0.57, toward no (uncertain).
- "daily" (context): removal +0.64, masking -2.09, toward yes (uncertain).
- "who" (context): removal +0.63, masking -1.10, toward yes (uncertain).
- "?" (question): removal -0.58, masking +4.05, toward no (uncertain).
- "eat" (question): removal -0.38, masking +0.21, toward no (uncertain).
- "," (context): removal -0.11, masking +3.30, toward no (uncertain).
- "." (context): removal +0.11, masking -1.24, toward yes (uncertain).
- "eats" (context): removal +0.06, masking -0.51, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "never", the answer becomes yes (score +4.57). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 2.64, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 4.37, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.149, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# x_sarah_3

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Sarah's brother eats meat daily, but Sarah is vegetarian."
Question: "Does Sarah eat meat?"

## Answer

The model answers **yes**: P(yes) = 79.1%, score m = z_yes − z_no = +2.22.

## Role of the context

Without context, the model would answer **no**: P(yes) = 35.7%, score -0.98.
The context therefore flips the answer.

- Whole context: removal +3.20, masking -0.94, toward yes (uncertain).
- Whole question: removal +3.28, masking +4.56, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "Sarah's", "meat", "eat".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Sarah's" (context): removal +7.00, masking +1.76, toward yes (established).
- "meat" (question): removal +3.38, masking +2.29, toward yes (established).
- "eat" (question): removal +3.34, masking +3.16, toward yes (established).
- "Does" (question): removal +2.13, masking +1.55, toward yes (established).
- "?" (question): removal +1.06, masking +1.26, toward yes (established).

Against the answer yes:
- "brother" (context): removal -1.81, masking -3.59, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Sarah" (question): removal -3.57, masking +0.25, toward no (uncertain).
- "vegetarian" (context): removal +3.56, masking -1.20, toward yes (uncertain).
- "Sarah" (context): removal +2.92, masking -0.61, toward yes (uncertain).
- "meat" (context): removal +2.57, masking -0.07, toward yes (uncertain).
- "." (context): removal +2.29, masking -0.20, toward yes (uncertain).
- "but" (context): removal -1.06, masking +3.58, toward no (uncertain).
- "is" (context): removal -0.97, masking +2.30, toward no (uncertain).
- "eats" (context): removal -0.69, masking +0.04, toward no (uncertain).
- "," (context): removal +0.56, masking -2.74, toward yes (uncertain).
- "daily" (context): removal +0.17, masking -1.16, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Sarah's", the answer becomes no (score -4.78). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -1.32, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 2.15, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.218, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# x_invest_noise_1

**Unreliable explanation.** Missed thresholds: stability, prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Company W doubled its profits this year. The CEO likes red cars."
Question: "Should we invest in company W?"

## Answer

The model answers **no**: P(yes) = 24.8%, score m = z_yes − z_no = -1.85.

## Role of the context

Without context, the model would answer **no**: P(yes) = 48.2%, score -0.12.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.73, masking -2.25, toward no (established).
- Whole question: removal -3.35, masking -0.18, toward no (established).
- Sentence "The CEO likes red cars.": removal -6.18, masking -5.47, toward no (established).
- Sentence "Company W doubled its profits this year.": removal -0.16, masking -0.18, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "this", "its", "W".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "this" (context): removal -1.05, masking -0.91, toward no (established).
- "its" (context): removal -1.01, masking -1.67, toward no (established).
- "W" (question): removal -0.93, masking -0.92, toward no (established).
- "?" (question): removal -0.85, masking -0.90, toward no (established).
- "doubled" (context): removal -0.71, masking -1.95, toward no (established).
- "The" (context): removal -0.48, masking -0.35, toward no (established).
- "year" (context): removal -0.47, masking -0.63, toward no (established).
- "cars" (context): removal -0.23, masking -0.63, toward no (established).
- "Should" (question): removal -0.14, masking -1.07, toward no (established).
- "." (context): removal -0.05, masking -1.06, toward no (established).

Against the answer no:
- "invest" (question): removal +1.55, masking +1.11, toward yes (established).
- "company" (question): removal +0.73, masking +2.25, toward yes (established).
- "profits" (context): removal +0.59, masking +0.15, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "likes" (context): removal +1.78, masking -0.44, toward yes (uncertain).
- "W" (context): removal +1.41, masking -1.58, toward yes (uncertain).
- "Company" (context): removal -0.44, masking +1.88, toward no (uncertain).
- "CEO" (context): removal +0.29, masking -0.89, toward yes (uncertain).
- "we" (question): removal +0.24, masking -0.66, toward yes (uncertain).
- "in" (question): removal +0.05, masking -0.72, toward yes (uncertain).
- "." (context): removal +0.04, masking -1.73, toward yes (uncertain).
- "red" (context): removal +7.2e-04, masking -0.66, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "this", "its", "W", the answer becomes yes (score +0.51). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.09, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.28, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.030, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.33, threshold ≥ 0.67: fails.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# x_invest_noise_2

**Unreliable explanation.** Missed thresholds: specificity, stability, prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "This year, the profits of company W doubled. Its CEO is fond of red cars."
Question: "Should we invest in company W?"

## Answer

The model answers **no**: P(yes) = 17.5%, score m = z_yes − z_no = -2.59.

## Role of the context

Without context, the model would answer **no**: P(yes) = 48.2%, score -0.12.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.47, masking -3.07, toward no (established).
- Whole question: removal -0.20, masking +2.30, toward no (uncertain).
- Sentence "Its CEO is fond of red cars.": removal -6.39, masking -8.68, toward no (established).
- Sentence "This year, the profits of company W doubled.": removal -1.11, masking -2.10, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "fond", "year", "red".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "fond" (context): removal -1.94, masking -1.13, toward no (established).
- "year" (context): removal -1.06, masking -2.03, toward no (established).
- "red" (context): removal -0.91, masking -0.83, toward no (established).
- "Should" (question): removal -0.73, masking -0.39, toward no (established).
- "W" (question): removal -0.66, masking -0.11, toward no (established).
- "is" (context): removal -0.62, masking -3.09, toward no (established).
- "." (context): removal -0.49, masking -1.38, toward no (established).
- "company" (context): removal -0.25, masking -0.72, toward no (established).
- "profits" (context): removal -0.19, masking -0.87, toward no (established).

Against the answer no:
- "company" (question): removal +1.53, masking +2.18, toward yes (established).
- "invest" (question): removal +1.20, masking +1.16, toward yes (established).
- "in" (question): removal +0.24, masking +1.21, toward yes (established).
- "cars" (context): removal +0.17, masking +0.42, toward yes (established).
- "CEO" (context): removal +0.13, masking +0.32, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "W" (context): removal +2.32, masking -3.88, toward yes (uncertain).
- "This" (context): removal +1.88, masking -1.96, toward yes (uncertain).
- "Its" (context): removal +0.65, masking -0.67, toward yes (uncertain).
- "." (context): removal +0.47, masking -2.49, toward yes (uncertain).
- "doubled" (context): removal +0.36, masking -1.61, toward yes (uncertain).
- "we" (question): removal +0.34, masking -0.72, toward yes (uncertain).
- "of" (context): removal +0.32, masking -0.96, toward yes (uncertain).
- "the" (context): removal +0.24, masking -2.26, toward yes (uncertain).
- "?" (question): removal -0.15, masking +0.78, toward no (uncertain).
- "," (context): removal +0.08, masking -1.15, toward yes (uncertain).
- "of" (context): removal +0.02, masking -1.12, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "fond", "year", "red", "Should", "W", "is", ".", the answer becomes yes (score +0.33). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 2.14, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.66, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.079, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.33, threshold ≥ 0.67: fails.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# x_invest_noise_3

**Unreliable explanation.** Missed thresholds: stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The CEO of company W likes red cars, and the company doubled its profits this year."
Question: "Is company W a good investment?"

## Answer

The model answers **no**: P(yes) = 20.8%, score m = z_yes − z_no = -2.23.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 53.4%, score +0.23.
The context therefore flips the answer.

- Whole context: removal -2.45, masking -0.25, toward no (established).
- Whole question: removal +1.00, masking +0.44, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "investment", "company", "of".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "investment" (question): removal -3.06, masking -2.87, toward no (established).
- "company" (context): removal -1.72, masking -1.41, toward no (established).
- "of" (context): removal -1.64, masking -2.38, toward no (established).
- "Is" (question): removal -1.22, masking -1.87, toward no (established).
- "W" (context): removal -1.10, masking -1.58, toward no (established).
- "year" (context): removal -1.05, masking -0.61, toward no (established).
- "likes" (context): removal -0.92, masking -0.86, toward no (established).
- "red" (context): removal -0.46, masking -0.62, toward no (established).
- "W" (question): removal -0.44, masking -0.34, toward no (established).
- "this" (context): removal -0.40, masking -0.86, toward no (established).
- "cars" (context): removal -0.31, masking -0.49, toward no (established).
- "good" (question): removal -0.12, masking -0.89, toward no (established).
- "company" (context): removal -0.11, masking -1.56, toward no (established).
- "CEO" (context): removal -0.05, masking -0.66, toward no (established).

Against the answer no:
- "profits" (context): removal +0.95, masking +0.15, toward yes (established).
- "and" (context): removal +0.42, masking +1.57, toward yes (established).
- "the" (context): removal +0.34, masking +0.25, toward yes (established).
- "company" (question): removal +0.19, masking +2.59, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal +2.44, masking -0.34, toward yes (uncertain).
- "?" (question): removal +0.85, masking -0.60, toward yes (uncertain).
- "its" (context): removal +0.55, masking -1.50, toward yes (uncertain).
- "," (context): removal +0.37, masking -0.37, toward yes (uncertain).
- "a" (question): removal +0.28, masking -0.47, toward yes (uncertain).
- "The" (context): removal -0.21, masking +1.74, toward no (uncertain).
- "doubled" (context): removal +0.17, masking -0.48, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "investment", the answer becomes yes (score +0.83). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.67, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.46, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.020, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
