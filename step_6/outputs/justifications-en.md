# sky_a

Context: "The sky is blue."
Question: "Is the sky blue?"

## Answer

The model answers **yes**: P(yes) = 99.7%, score m = z_yes − z_no = +9.90.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.0%, score +5.78.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.12, masking +11.17, toward yes (established).
- Whole question: removal +0.36, masking +4.93, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "blue" (context): removal +4.50, masking +3.86, toward yes (established).
- "sky" (context): removal +3.09, masking +2.61, toward yes (established).
- "blue" (question): removal +1.35, masking +5.73, toward yes (established).
- "is" (context): removal +0.91, masking +3.10, toward yes (established).
- "?" (question): removal +0.80, masking +3.33, toward yes (established).
- "Is" (question): removal +0.70, masking +0.40, toward yes (established).
- "sky" (question): removal +0.32, masking +3.15, toward yes (established).
- "The" (context): removal +0.08, masking +0.83, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal -0.55, masking +1.31, toward no (uncertain).
- "." (context): removal -0.15, masking +0.11, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "blue", "sky", "blue" makes the answer become no (score -1.68). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("blue", "sky", "blue") moves the score back by +11.59 toward the other answer; the sum of their individual weights is +8.94.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# sky_b

Context: "The sky is green."
Question: "Is the sky blue?"

## Answer

The model answers **yes**: P(yes) = 64.9%, score m = z_yes − z_no = +1.02.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.0%, score +5.78.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -4.76, masking +2.29, toward no (uncertain).
- Whole question: removal +2.32, masking +3.42, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "?" (question): removal +4.15, masking +2.77, toward yes (established).
- "blue" (question): removal +3.43, masking +3.49, toward yes (established).
- "sky" (context): removal +1.95, masking +1.76, toward yes (established).
- "sky" (question): removal +0.63, masking +3.72, toward yes (established).
- "The" (context): removal +0.32, masking +0.45, toward yes (established).

Against the answer yes:
- "green" (context): removal -4.38, masking -5.03, toward no (established).
- "Is" (question): removal -1.30, masking -0.17, toward no (established).
- "is" (context): removal -0.25, masking -0.92, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal -2.09, masking +0.52, toward no (uncertain).
- "." (context): removal +0.19, masking -2.68, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "?" makes the answer become no (score -3.13). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("?", "blue", "sky") moves the score back by +4.41 toward the other answer; the sum of their individual weights is +9.53.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# drink_a

Context: "Anna ordered coffee, not tea."
Question: "Did Anna order coffee?"

## Answer

The model answers **yes**: P(yes) = 96.2%, score m = z_yes − z_no = +5.37.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.0%, score +5.29.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.08, masking -0.13, toward yes (uncertain).
- Whole question: removal -0.43, masking +0.18, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "coffee" (context): removal +8.30, masking +8.02, toward yes (established).
- "order" (question): removal +3.99, masking +2.76, toward yes (established).
- "ordered" (context): removal +2.28, masking +6.40, toward yes (established).
- "not" (context): removal +1.52, masking +1.28, toward yes (established).
- "," (context): removal +1.23, masking +3.44, toward yes (established).
- "coffee" (question): removal +0.33, masking +2.12, toward yes (established).

Against the answer yes:
- "Anna" (question): removal -2.51, masking -2.28, toward no (established).
- "." (context): removal -1.09, masking -0.93, toward no (established).
- "Did" (question): removal -0.39, masking -0.77, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "tea" (context): removal +2.17, masking -0.95, toward yes (uncertain).
- "Anna" (context): removal +0.59, masking -1.04, toward yes (uncertain).
- "?" (question): removal -0.10, masking +3.50, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "coffee", the answer becomes no (score -2.93). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("coffee", "order", "ordered") moves the score back by +9.87 toward the other answer; the sum of their individual weights is +14.57.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# drink_b

Context: "Anna ordered tea, not coffee."
Question: "Did Anna order coffee?"

## Answer

The model answers **no**: P(yes) = 42.3%, score m = z_yes − z_no = -0.51.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.0%, score +5.29.
The context therefore flips the answer.

- Whole context: removal -5.80, masking -6.01, toward no (established).
- Whole question: removal -6.51, masking -6.05, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "coffee" (question): removal -3.32, masking -2.46, toward no (established).
- "," (context): removal -0.84, masking -0.79, toward no (established).

Against the answer no:
- "coffee" (context): removal +2.98, masking +3.03, toward yes (established).
- "Did" (question): removal +1.98, masking +0.06, toward yes (established).
- "tea" (context): removal +0.99, masking +0.68, toward yes (established).
- "ordered" (context): removal +0.50, masking +0.08, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "not" (context): removal -3.19, masking +0.58, toward no (uncertain).
- "." (context): removal +0.60, masking -1.16, toward yes (uncertain).
- "order" (question): removal +0.27, masking -0.73, toward yes (uncertain).
- "Anna" (context): removal +0.23, masking -3.79, toward yes (uncertain).
- "Anna" (question): removal -0.19, masking +3.68, toward no (uncertain).
- "?" (question): removal +0.06, masking -0.74, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "coffee", the answer becomes yes (score +2.81). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 2 heaviest words together ("coffee", ",") moves the score back by +3.29 toward the other answer; the sum of their individual weights is +4.16.
Out of 100 removals of 2 randomly drawn words, 16 move the score back at least as much: p = 0.168.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# fever_a

Context: "{"patient": "P-102", "temperature_c": 39.2}"
Question: "Does the patient have a fever?"

## Answer

The model answers **yes**: P(yes) = 99.1%, score m = z_yes − z_no = +7.86.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.0%, score +4.08.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.78, masking +6.30, toward yes (established).
- Whole question: removal +4.17, masking +8.80, toward yes (established).
- Sentence "{"patient": "P-102", "temperature_c": 39.": removal +5.40, masking +6.05, toward yes (established).
- Sentence "2}": removal +1.36, masking +2.06, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fever" (question): removal +6.93, masking +5.20, toward yes (established).
- "102" (context): removal +4.26, masking +1.19, toward yes (established).
- "Does" (question): removal +2.60, masking +1.82, toward yes (established).
- "-" (context): removal +2.49, masking +0.68, toward yes (established).
- ""," (context): removal +2.22, masking +1.89, toward yes (established).
- "":" (context): removal +2.15, masking +0.88, toward yes (established).
- "39" (context): removal +1.48, masking +0.69, toward yes (established).
- "temperature_c" (context): removal +1.46, masking +0.49, toward yes (established).
- "have" (question): removal +1.39, masking +2.09, toward yes (established).
- "}" (context): removal +0.86, masking +1.71, toward yes (established).
- "patient" (context): removal +0.60, masking +1.59, toward yes (established).
- "?" (question): removal +0.09, masking +4.83, toward yes (established).
- "2" (context): removal +0.05, masking +0.25, toward yes (established).

Against the answer yes:
- "":" (context): removal -1.29, masking -1.33, toward no (established).
- "." (context): removal -0.35, masking -1.09, toward no (established).
- """ (context): removal -0.22, masking -1.17, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "P" (context): removal +6.16, masking -0.04, toward yes (uncertain).
- "a" (question): removal -1.11, masking +3.53, toward no (uncertain).
- "the" (question): removal -0.96, masking +2.12, toward no (uncertain).
- "{"" (context): removal -0.69, masking +1.21, toward no (uncertain).
- "patient" (question): removal -0.23, masking +0.51, toward no (uncertain).
- """ (context): removal +0.12, masking -0.14, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "fever", "102", "Does", the answer becomes no (score -0.54). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("fever", "102", "Does") moves the score back by +8.40 toward the other answer; the sum of their individual weights is +13.80.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# fever_b

Context: "{"patient": "P-102", "temperature_c": 36.8}"
Question: "Does the patient have a fever?"

## Answer

The model answers **yes**: P(yes) = 98.3%, score m = z_yes − z_no = +6.72.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.0%, score +4.08.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.64, masking +5.15, toward yes (established).
- Whole question: removal +4.95, masking +7.48, toward yes (established).
- Sentence "{"patient": "P-102", "temperature_c": 36.": removal +4.32, masking +5.20, toward yes (established).
- Sentence "8}": removal +1.09, masking +0.59, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fever" (question): removal +6.70, masking +5.01, toward yes (established).
- "102" (context): removal +5.13, masking +0.67, toward yes (established).
- ""," (context): removal +3.45, masking +1.07, toward yes (established).
- "Does" (question): removal +3.28, masking +2.47, toward yes (established).
- "":" (context): removal +2.86, masking +0.86, toward yes (established).
- "patient" (context): removal +1.54, masking +1.08, toward yes (established).
- "have" (question): removal +1.34, masking +1.44, toward yes (established).
- "temperature_c" (context): removal +1.00, masking +0.41, toward yes (established).
- "}" (context): removal +0.41, masking +1.18, toward yes (established).
- "?" (question): removal +0.08, masking +3.28, toward yes (established).

Against the answer yes:
- "." (context): removal -1.69, masking -1.72, toward no (established).
- "8" (context): removal -1.15, masking -1.58, toward no (established).
- "":" (context): removal -0.96, masking -1.39, toward no (established).
- "36" (context): removal -0.45, masking -2.10, toward no (established).
- """ (context): removal -0.07, masking -1.81, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "P" (context): removal +5.41, masking -0.71, toward yes (uncertain).
- "-" (context): removal +3.88, masking -0.26, toward yes (uncertain).
- "a" (question): removal -1.17, masking +2.93, toward no (uncertain).
- "{"" (context): removal -0.88, masking +0.43, toward no (uncertain).
- "the" (question): removal -0.79, masking +2.19, toward no (uncertain).
- "patient" (question): removal -0.07, masking +0.04, toward no (uncertain).
- """ (context): removal +0.06, masking -0.33, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "fever", "102", the answer becomes no (score -0.13). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("fever", "102", "",") moves the score back by +6.16 toward the other answer; the sum of their individual weights is +15.29.
Out of 100 removals of 3 randomly drawn words, 11 move the score back at least as much: p = 0.119.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# door_a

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

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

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

## Ranking check

Removing the 3 heaviest words together ("door", "open", "open") moves the score back by +11.82 toward the other answer; the sum of their individual weights is +14.06.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# door_b

Context: "The door is closed."
Question: "Is the door open?"

## Answer

The model answers **yes**: P(yes) = 92.6%, score m = z_yes − z_no = +4.21.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.7%, score +6.22.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.02, masking +1.39, toward no (uncertain).
- Whole question: removal -3.67, masking -0.73, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "door" (context): removal +3.90, masking +6.89, toward yes (established).
- "Is" (question): removal +3.56, masking +0.25, toward yes (established).
- "is" (context): removal +2.16, masking +0.04, toward yes (established).
- "." (context): removal +1.84, masking +7.14, toward yes (established).

Against the answer yes:
- "closed" (context): removal -2.41, masking -1.87, toward no (established).
- "open" (question): removal -1.22, masking -0.29, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "door" (question): removal -1.79, masking +2.40, toward no (uncertain).
- "The" (context): removal -1.31, masking +1.23, toward no (uncertain).
- "?" (question): removal -0.08, masking +2.97, toward no (uncertain).
- "the" (question): removal -2.7e-04, masking +7.25, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "door", "Is", the answer becomes no (score -0.55). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("door", "Is", "is") moves the score back by +4.13 toward the other answer; the sum of their individual weights is +9.62.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# light_a

Context: "The kitchen light is on."
Question: "Is the kitchen light on?"

## Answer

The model answers **yes**: P(yes) = 99.8%, score m = z_yes − z_no = +10.79.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.5%, score +7.02.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.77, masking +6.06, toward yes (established).
- Whole question: removal +0.82, masking +3.16, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "light" (context): removal +4.21, masking +5.59, toward yes (established).
- "Is" (question): removal +2.80, masking +1.49, toward yes (established).
- "on" (context): removal +2.36, masking +1.57, toward yes (established).
- "light" (question): removal +2.04, masking +2.84, toward yes (established).
- "is" (context): removal +1.85, masking +3.32, toward yes (established).
- "on" (question): removal +1.75, masking +2.38, toward yes (established).
- "kitchen" (context): removal +1.36, masking +6.00, toward yes (established).
- "?" (question): removal +1.18, masking +1.26, toward yes (established).
- "kitchen" (question): removal +0.19, masking +5.08, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "The" (context): removal -0.93, masking +2.70, toward no (uncertain).
- "the" (question): removal -0.10, masking +3.44, toward no (uncertain).
- "." (context): removal -4.7e-03, masking +1.02, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "light", "Is", "on", "light", "is", "on", "kitchen", "?", "kitchen", the answer becomes no (score -1.07). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("light", "Is", "on") moves the score back by +7.01 toward the other answer; the sum of their individual weights is +9.37.
Out of 100 removals of 3 randomly drawn words, 11 move the score back at least as much: p = 0.119.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# light_b

Context: "The kitchen light is off."
Question: "Is the kitchen light on?"

## Answer

The model answers **no**: P(yes) = 19.8%, score m = z_yes − z_no = -2.33.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.5%, score +7.02.
The context therefore flips the answer.

- Whole context: removal -9.34, masking -7.06, toward no (established).
- Whole question: removal -13.41, masking -8.72, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "off" (context): removal -10.75, masking -11.55, toward no (established).
- "on" (question): removal -10.10, masking -7.27, toward no (established).
- "Is" (question): removal -3.68, masking -6.66, toward no (established).
- "?" (question): removal -2.33, masking -3.99, toward no (established).
- "light" (context): removal -2.32, masking -4.40, toward no (established).
- "kitchen" (context): removal -2.30, masking -5.87, toward no (established).
- "." (context): removal -1.96, masking -5.10, toward no (established).
- "the" (question): removal -1.42, masking -3.31, toward no (established).
- "The" (context): removal -0.63, masking -5.02, toward no (established).
- "is" (context): removal -0.34, masking -9.80, toward no (established).

Against the answer no:
- "light" (question): removal +2.25, masking +2.62, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "kitchen" (question): removal +1.24, masking -0.69, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "off", the answer becomes yes (score +8.43). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("off", "on", "Is") moves the score back by +9.48 toward the other answer; the sum of their individual weights is +24.54.
Out of 100 removals of 3 randomly drawn words, 21 move the score back at least as much: p = 0.218.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# age_a

Context: "Paul is older than Marie."
Question: "Is Paul older than Marie?"

## Answer

The model answers **yes**: P(yes) = 84.3%, score m = z_yes − z_no = +2.80.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 85.5%, score +2.95.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.15, masking -0.68, toward no (established).
- Whole question: removal +0.02, masking +2.92, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Paul" (question): removal +3.85, masking +1.40, toward yes (established).
- "older" (context): removal +2.02, masking +0.38, toward yes (established).
- "Is" (question): removal +1.62, masking +0.58, toward yes (established).
- "older" (question): removal +1.03, masking +1.12, toward yes (established).
- "?" (question): removal +0.53, masking +1.83, toward yes (established).
- "Marie" (question): removal +0.13, masking +0.19, toward yes (established).

Against the answer yes:
- "." (context): removal -1.22, masking -0.93, toward no (established).
- "is" (context): removal -0.38, masking -0.62, toward no (established).
- "than" (context): removal -0.15, masking -1.78, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Marie" (context): removal +1.48, masking -0.43, toward yes (uncertain).
- "than" (question): removal +1.03, masking -1.22, toward yes (uncertain).
- "Paul" (context): removal +0.52, masking -0.26, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Paul", the answer becomes no (score -1.05). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Paul", "older", "Is") moves the score back by +3.77 toward the other answer; the sum of their individual weights is +7.48.
Out of 100 removals of 3 randomly drawn words, 13 move the score back at least as much: p = 0.139.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# age_b

Context: "Paul is younger than Marie."
Question: "Is Paul older than Marie?"

## Answer

The model answers **yes**: P(yes) = 84.8%, score m = z_yes − z_no = +2.87.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 85.5%, score +2.95.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.08, masking -0.61, toward no (established).
- Whole question: removal -0.53, masking +2.78, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Marie" (context): removal +2.09, masking +0.05, toward yes (established).
- "younger" (context): removal +2.08, masking +0.45, toward yes (established).
- "than" (context): removal +1.60, masking +1.04, toward yes (established).
- "Paul" (question): removal +1.40, masking +1.86, toward yes (established).
- "?" (question): removal +1.33, masking +2.37, toward yes (established).
- "Is" (question): removal +1.05, masking +1.58, toward yes (established).
- "Marie" (question): removal +0.54, masking +0.43, toward yes (established).
- "older" (question): removal +0.16, masking +1.58, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -1.00, masking +1.83, toward no (uncertain).
- "than" (question): removal +0.80, masking -0.29, toward yes (uncertain).
- "Paul" (context): removal +0.69, masking -0.83, toward yes (uncertain).
- "is" (context): removal +0.10, masking -0.22, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Marie", "younger", "than", "Paul", "?", the answer becomes no (score -0.44). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Marie", "younger", "than") moves the score back by +1.68 toward the other answer; the sum of their individual weights is +5.78.
Out of 100 removals of 3 randomly drawn words, 56 move the score back at least as much: p = 0.564.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# order_a

Context: "{"order": "A-17", "status": "shipped"}"
Question: "Has the order been shipped?"

## Answer

The model answers **yes**: P(yes) = 99.7%, score m = z_yes − z_no = +9.65.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.1%, score +3.88.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +5.77, masking +9.44, toward yes (established).
- Whole question: removal +6.44, masking +8.60, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "status" (context): removal +10.02, masking +1.35, toward yes (established).
- "shipped" (context): removal +8.60, masking +7.96, toward yes (established).
- "Has" (question): removal +7.54, masking +7.13, toward yes (established).
- "?" (question): removal +4.79, masking +3.30, toward yes (established).
- "":" (context): removal +2.08, masking +4.97, toward yes (established).
- """ (context): removal +1.68, masking +5.78, toward yes (established).
- "order" (question): removal +1.67, masking +2.83, toward yes (established).
- "}" (context): removal +1.42, masking +3.69, toward yes (established).
- "shipped" (question): removal +1.33, masking +3.83, toward yes (established).
- "the" (question): removal +1.32, masking +2.87, toward yes (established).
- "been" (question): removal +1.26, masking +4.86, toward yes (established).
- "A" (context): removal +0.92, masking +1.61, toward yes (established).
- ""," (context): removal +0.35, masking +2.45, toward yes (established).
- "order" (context): removal +0.25, masking +4.99, toward yes (established).
- "":" (context): removal +0.18, masking +5.71, toward yes (established).
- """ (context): removal +0.03, masking +1.81, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "{"" (context): removal -4.24, masking +4.41, toward no (uncertain).
- """ (context): removal -0.85, masking +1.81, toward no (uncertain).
- """ (context): removal +0.41, masking -0.54, toward yes (uncertain).
- "17" (context): removal -0.35, masking +2.73, toward no (uncertain).
- "-" (context): removal -0.31, masking +1.73, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "status", the answer becomes no (score -0.37). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("status", "shipped", "Has") moves the score back by +10.47 toward the other answer; the sum of their individual weights is +26.16.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# order_b

Context: "{"order": "A-17", "status": "returned"}"
Question: "Has the order been shipped?"

## Answer

The model answers **no**: P(yes) = 7.0%, score m = z_yes − z_no = -4.30.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.1%, score +3.88.
The context therefore flips the answer.

- Whole context: removal -8.18, masking -4.51, toward no (established).
- Whole question: removal -5.15, masking -3.63, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "returned" (context): removal -5.35, masking -5.98, toward no (established).
- "shipped" (question): removal -0.63, masking -1.32, toward no (established).
- """ (context): removal -7.8e-03, masking -2.20, toward no (established).

Against the answer no:
- "Has" (question): removal +5.34, masking +1.19, toward yes (established).
- ""," (context): removal +4.22, masking +3.48, toward yes (established).
- "{"" (context): removal +4.01, masking +1.86, toward yes (established).
- "order" (context): removal +3.89, masking +2.68, toward yes (established).
- "17" (context): removal +2.63, masking +1.59, toward yes (established).
- "status" (context): removal +2.37, masking +4.07, toward yes (established).
- "":" (context): removal +2.22, masking +0.05, toward yes (established).
- "order" (question): removal +2.02, masking +8.62, toward yes (established).
- "the" (question): removal +1.72, masking +0.68, toward yes (established).
- "-" (context): removal +0.96, masking +1.62, toward yes (established).
- """ (context): removal +0.90, masking +3.34, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "":" (context): removal +6.64, masking -3.38, toward yes (uncertain).
- "?" (question): removal +2.26, masking -0.54, toward yes (uncertain).
- "been" (question): removal +2.02, masking -0.12, toward yes (uncertain).
- """ (context): removal +1.78, masking -3.76, toward yes (uncertain).
- "A" (context): removal +0.73, masking -0.99, toward yes (uncertain).
- """ (context): removal +0.52, masking -3.24, toward yes (uncertain).
- "}" (context): removal +0.14, masking -2.76, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "returned", the answer becomes yes (score +1.05). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("returned", "shipped", """) moves the score back by +5.75 toward the other answer; the sum of their individual weights is +5.98.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# city_a

Context: "Lena lives in Paris."
Question: "Does Lena live in Paris?"

## Answer

The model answers **yes**: P(yes) = 99.8%, score m = z_yes − z_no = +10.65.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 65.5%, score +1.07.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +9.59, masking +10.23, toward yes (established).
- Whole question: removal +12.12, masking +11.51, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Paris" (context): removal +7.65, masking +4.54, toward yes (established).
- "Paris" (question): removal +4.77, masking +5.47, toward yes (established).
- "Lena" (question): removal +3.35, masking +8.24, toward yes (established).
- "Lena" (context): removal +3.31, masking +5.23, toward yes (established).
- "lives" (context): removal +2.44, masking +1.04, toward yes (established).
- "in" (question): removal +1.93, masking +6.46, toward yes (established).
- "in" (context): removal +1.68, masking +5.91, toward yes (established).
- "Does" (question): removal +1.41, masking +2.87, toward yes (established).
- "live" (question): removal +0.65, masking +0.06, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -1.36, masking +1.55, toward no (uncertain).
- "?" (question): removal -0.18, masking +6.95, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Paris", "Paris", "Lena", "Lena", "lives", the answer becomes no (score -0.12). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Paris", "Paris", "Lena") moves the score back by +7.48 toward the other answer; the sum of their individual weights is +15.77.
Out of 100 removals of 3 randomly drawn words, 39 move the score back at least as much: p = 0.396.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# city_b

Context: "Lena lives in Rome."
Question: "Does Lena live in Paris?"

## Answer

The model answers **yes**: P(yes) = 52.0%, score m = z_yes − z_no = +0.13.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 65.5%, score +1.07.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.94, masking -0.29, toward no (established).
- Whole question: removal +4.18, masking +2.55, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "lives" (context): removal +6.22, masking +5.30, toward yes (established).
- "Lena" (context): removal +3.13, masking +4.70, toward yes (established).
- "Lena" (question): removal +0.76, masking +3.11, toward yes (established).

Against the answer yes:
- "Paris" (question): removal -4.24, masking -4.13, toward no (established).
- "Rome" (context): removal -2.88, masking -5.99, toward no (established).
- "Does" (question): removal -1.08, masking -0.21, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "in" (context): removal +5.91, masking -2.64, toward yes (uncertain).
- "." (context): removal +3.31, masking -0.72, toward yes (uncertain).
- "in" (question): removal +2.12, masking -0.71, toward yes (uncertain).
- "?" (question): removal -0.57, masking +0.30, toward no (uncertain).
- "live" (question): removal -0.21, masking +5.06, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "lives", the answer becomes no (score -6.09). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("lives", "Lena", "Lena") moves the score back by +0.91 toward the other answer; the sum of their individual weights is +10.11.
Out of 100 removals of 3 randomly drawn words, 54 move the score back at least as much: p = 0.545.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# basket_a

Context: "There are no apples in the basket."
Question: "Is the basket empty?"

## Answer

The model answers **no**: P(yes) = 49.5%, score m = z_yes − z_no = -0.03.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.2%, score +5.90.
The context therefore flips the answer.

- Whole context: removal -5.94, masking -2.88, toward no (established).
- Whole question: removal -1.43, masking +1.75, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "apples" (context): removal -1.76, masking -2.43, toward no (established).
- "basket" (question): removal -1.31, masking -1.65, toward no (established).
- "are" (context): removal -1.25, masking -0.37, toward no (established).
- "in" (context): removal -0.92, masking -3.63, toward no (established).
- "?" (question): removal -0.65, masking -1.18, toward no (established).
- "Is" (question): removal -0.51, masking -1.09, toward no (established).
- "the" (question): removal -0.34, masking -1.46, toward no (established).

Against the answer no:
- "basket" (context): removal +0.76, masking +0.84, toward yes (established).
- "There" (context): removal +0.30, masking +0.96, toward yes (established).
- "empty" (question): removal +0.27, masking +1.89, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "no" (context): removal -0.83, masking +0.74, toward no (uncertain).
- "." (context): removal +0.39, masking -1.48, toward yes (uncertain).
- "the" (context): removal +0.18, masking -0.60, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "apples", the answer becomes yes (score +1.72). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("apples", "basket", "are") moves the score back by -2.20 toward the other answer; the sum of their individual weights is +4.32.
Out of 100 removals of 3 randomly drawn words, 88 move the score back at least as much: p = 0.881.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# basket_b

Context: "There are three apples in the basket."
Question: "Is the basket empty?"

## Answer

The model answers **yes**: P(yes) = 56.2%, score m = z_yes − z_no = +0.42.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.2%, score +5.90.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -5.49, masking -2.43, toward no (established).
- Whole question: removal -5.39, masking -4.55, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "apples" (context): removal +0.83, masking +3.72, toward yes (established).
- "basket" (question): removal +0.80, masking +0.93, toward yes (established).
- "in" (context): removal +0.63, masking +0.39, toward yes (established).

Against the answer yes:
- "empty" (question): removal -2.03, masking -1.40, toward no (established).
- "There" (context): removal -0.81, masking -3.38, toward no (established).
- "." (context): removal -0.24, masking -2.85, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -1.57, masking +0.84, toward no (uncertain).
- "basket" (context): removal +1.08, masking -0.51, toward yes (uncertain).
- "the" (question): removal -0.78, masking +0.54, toward no (uncertain).
- "Is" (question): removal -0.75, masking +1.07, toward no (uncertain).
- "are" (context): removal +0.57, masking -2.40, toward yes (uncertain).
- "the" (context): removal +0.39, masking -2.12, toward yes (uncertain).
- "three" (context): removal -0.38, masking +1.19, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "apples", the answer becomes no (score -0.41). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("apples", "basket", "in") moves the score back by +1.75 toward the other answer; the sum of their individual weights is +2.25.
Out of 100 removals of 3 randomly drawn words, 19 move the score back at least as much: p = 0.198.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# ask_drink_a

Context: "Anna ordered tea."
Question: "Did Anna order tea?"

## Answer

The model answers **yes**: P(yes) = 99.0%, score m = z_yes − z_no = +7.67.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 94.4%, score +4.70.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.97, masking +1.58, toward yes (established).
- Whole question: removal -0.64, masking +0.47, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "order" (question): removal +4.16, masking +5.78, toward yes (established).
- "tea" (context): removal +3.64, masking +3.76, toward yes (established).
- "ordered" (context): removal +2.53, masking +6.36, toward yes (established).
- "Anna" (context): removal +1.21, masking +1.79, toward yes (established).
- "tea" (question): removal +0.53, masking +3.70, toward yes (established).
- "?" (question): removal +0.44, masking +5.16, toward yes (established).

Against the answer yes:
- "Anna" (question): removal -1.72, masking -0.10, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -1.54, masking +0.99, toward no (uncertain).
- "Did" (question): removal -0.27, masking +0.18, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "order", "tea", "ordered", "Anna", "tea", the answer becomes no (score -1.26). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("order", "tea", "ordered") moves the score back by +3.62 toward the other answer; the sum of their individual weights is +10.33.
Out of 100 removals of 3 randomly drawn words, 31 move the score back at least as much: p = 0.317.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# ask_drink_b

Context: "Anna ordered tea."
Question: "Did Anna order coffee?"

## Answer

The model answers **no**: P(yes) = 38.5%, score m = z_yes − z_no = -0.78.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.0%, score +5.29.
The context therefore flips the answer.

- Whole context: removal -6.07, masking -6.20, toward no (established).
- Whole question: removal -9.09, masking -7.99, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "coffee" (question): removal -7.93, masking -4.76, toward no (established).
- "tea" (context): removal -4.75, masking -4.13, toward no (established).
- "Did" (question): removal -3.01, masking -2.16, toward no (established).
- "?" (question): removal -2.19, masking -2.22, toward no (established).
- "Anna" (context): removal -2.11, masking -1.20, toward no (established).

Against the answer no:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Anna" (question): removal -3.14, masking +2.81, toward no (uncertain).
- "." (context): removal -0.64, masking +1.72, toward no (uncertain).
- "order" (question): removal -0.42, masking +1.32, toward no (uncertain).
- "ordered" (context): removal -0.31, masking +0.43, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "coffee", the answer becomes yes (score +7.14). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("coffee", "tea", "Did") moves the score back by +7.70 toward the other answer; the sum of their individual weights is +15.69.
Out of 100 removals of 3 randomly drawn words, 10 move the score back at least as much: p = 0.109.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# ask_day_a

Context: "The meeting was moved to Friday."
Question: "Is the meeting on Friday?"

## Answer

The model answers **yes**: P(yes) = 91.5%, score m = z_yes − z_no = +3.95.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.2%, score +5.39.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.44, masking -1.19, toward no (established).
- Whole question: removal -4.02, masking +3.69, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "to" (context): removal +3.48, masking +1.99, toward yes (established).
- "Friday" (context): removal +2.69, masking +2.94, toward yes (established).
- "meeting" (context): removal +1.53, masking +0.10, toward yes (established).
- "on" (question): removal +0.65, masking +0.37, toward yes (established).
- "." (context): removal +0.31, masking +1.62, toward yes (established).

Against the answer yes:
- "meeting" (question): removal -3.36, masking -1.77, toward no (established).
- "was" (context): removal -2.55, masking -1.55, toward no (established).
- "moved" (context): removal -2.25, masking -2.91, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -2.48, masking +1.48, toward no (uncertain).
- "The" (context): removal +1.39, masking -0.82, toward yes (uncertain).
- "Is" (question): removal +1.14, masking -1.27, toward yes (uncertain).
- "Friday" (question): removal -0.98, masking +2.92, toward no (uncertain).
- "the" (question): removal +0.77, masking -1.00, toward yes (uncertain).

## Flip

Removing the 5 words that support the answer ("to", "Friday", "meeting", "on", ".") does not change it (final score +3.01).

## Ranking check

Removing the 3 heaviest words together ("to", "Friday", "meeting") moves the score back by +2.06 toward the other answer; the sum of their individual weights is +7.69.
Out of 100 removals of 3 randomly drawn words, 22 move the score back at least as much: p = 0.228.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# ask_day_b

Context: "The meeting was moved to Friday."
Question: "Is the meeting on Monday?"

## Answer

The model answers **no**: P(yes) = 42.5%, score m = z_yes − z_no = -0.50.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.6%, score +5.55.
The context therefore flips the answer.

- Whole context: removal -6.06, masking -4.93, toward no (established).
- Whole question: removal -8.47, masking -0.77, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "Monday" (question): removal -5.44, masking -1.54, toward no (established).
- "on" (question): removal -3.54, masking -3.64, toward no (established).
- "meeting" (question): removal -3.29, masking -1.11, toward no (established).
- "?" (question): removal -2.91, masking -2.22, toward no (established).
- "Is" (question): removal -2.04, masking -2.33, toward no (established).
- "Friday" (context): removal -1.98, masking -1.58, toward no (established).
- "the" (question): removal -1.84, masking -1.88, toward no (established).
- "The" (context): removal -1.03, masking -0.35, toward no (established).
- "." (context): removal -0.74, masking -1.59, toward no (established).

Against the answer no:
- "was" (context): removal +0.63, masking +0.39, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "moved" (context): removal -2.21, masking +2.16, toward no (uncertain).
- "meeting" (context): removal -1.34, masking +0.36, toward no (uncertain).
- "to" (context): removal +1.00, masking -1.09, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Monday", the answer becomes yes (score +4.94). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Monday", "on", "meeting") moves the score back by +5.51 toward the other answer; the sum of their individual weights is +12.26.
Out of 100 removals of 3 randomly drawn words, 6 move the score back at least as much: p = 0.069.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# exam_a

Context: "The student passed the exam."
Question: "Did the student pass the exam?"

## Answer

The model answers **yes**: P(yes) = 99.7%, score m = z_yes − z_no = +9.51.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.8%, score +4.03.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +5.48, masking +8.46, toward yes (established).
- Whole question: removal +1.37, masking +3.51, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "passed" (context): removal +8.87, masking +8.24, toward yes (established).
- "pass" (question): removal +4.16, masking +6.48, toward yes (established).
- "exam" (context): removal +4.00, masking +1.99, toward yes (established).
- "exam" (question): removal +2.81, masking +4.51, toward yes (established).
- "student" (context): removal +2.76, masking +2.62, toward yes (established).
- "student" (question): removal +1.66, masking +2.58, toward yes (established).
- "the" (context): removal +1.31, masking +4.09, toward yes (established).
- "Did" (question): removal +1.19, masking +1.38, toward yes (established).
- "the" (question): removal +0.34, masking +2.68, toward yes (established).
- "The" (context): removal +0.07, masking +1.90, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "." (context): removal -2.98, masking +0.08, toward no (uncertain).
- "the" (question): removal -0.89, masking +0.22, toward no (uncertain).
- "?" (question): removal -0.72, masking +1.58, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "passed", "pass", "exam", "exam", "student", "student", "the", "Did", the answer becomes no (score -0.60). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("passed", "pass", "exam") moves the score back by +8.45 toward the other answer; the sum of their individual weights is +17.03.
Out of 100 removals of 3 randomly drawn words, 8 move the score back at least as much: p = 0.089.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# exam_b

Context: "The student failed the exam."
Question: "Did the student pass the exam?"

## Answer

The model answers **no**: P(yes) = 2.4%, score m = z_yes − z_no = -6.17.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.8%, score +4.03.
The context therefore flips the answer.

- Whole context: removal -10.20, masking -7.21, toward no (established).
- Whole question: removal -14.56, masking -11.17, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "pass" (question): removal -10.88, masking -7.61, toward no (established).
- "Did" (question): removal -8.02, masking -6.02, toward no (established).
- "failed" (context): removal -6.81, masking -7.44, toward no (established).
- "exam" (context): removal -3.75, masking -2.27, toward no (established).
- "exam" (question): removal -3.38, masking -2.03, toward no (established).
- "The" (context): removal -2.27, masking -4.31, toward no (established).
- "student" (context): removal -2.18, masking -2.62, toward no (established).
- "student" (question): removal -1.08, masking -1.80, toward no (established).
- "?" (question): removal -1.01, masking -0.16, toward no (established).
- "." (context): removal -0.71, masking -1.57, toward no (established).

Against the answer no:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "the" (context): removal -4.34, masking +2.12, toward no (uncertain).
- "the" (question): removal -1.09, masking +2.31, toward no (uncertain).
- "the" (question): removal -0.13, masking +0.66, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "pass", the answer becomes yes (score +4.71). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("pass", "Did", "failed") moves the score back by +9.50 toward the other answer; the sum of their individual weights is +25.70.
Out of 100 removals of 3 randomly drawn words, 23 move the score back at least as much: p = 0.238.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# subscribed_a

Context: "{"user": "u-31", "subscribed": true}"
Question: "Is the user subscribed?"

## Answer

The model answers **yes**: P(yes) = 50.9%, score m = z_yes − z_no = +0.06.

## Role of the context

Without context, the model would answer **no**: P(yes) = 25.5%, score -1.79.
So the context flips the answer.

- Whole context: removal +1.85, masking +1.28, toward yes (established).
- Whole question: removal +4.60, masking +1.28, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "user" (question): removal +6.47, masking +0.06, toward yes (established).
- "subscribed" (question): removal +5.39, masking +3.32, toward yes (established).
- "?" (question): removal +5.29, masking +1.33, toward yes (established).
- "subscribed" (context): removal +1.65, masking +0.71, toward yes (established).

Against the answer yes:
- ""," (context): removal -3.85, masking -6.43, toward no (established).
- "31" (context): removal -3.31, masking -3.95, toward no (established).
- "":" (context): removal -2.63, masking -3.95, toward no (established).
- "-" (context): removal -2.50, masking -3.33, toward no (established).
- "the" (question): removal -1.57, masking -4.76, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "true" (context): removal +6.59, masking -1.62, toward yes (uncertain).
- """ (context): removal +5.02, masking -4.03, toward yes (uncertain).
- "{"" (context): removal -2.49, masking +2.59, toward no (uncertain).
- """ (context): removal +1.91, masking -1.26, toward yes (uncertain).
- "}" (context): removal +1.27, masking -2.60, toward yes (uncertain).
- "u" (context): removal +0.50, masking -2.59, toward yes (uncertain).
- "Is" (question): removal -0.50, masking +2.44, toward no (uncertain).
- "user" (context): removal +0.46, masking -1.18, toward yes (uncertain).
- "":" (context): removal +0.43, masking -3.88, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "user" makes the answer become no (score -6.41). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("user", "subscribed", "?") moves the score back by +4.81 toward the other answer; the sum of their individual weights is +17.15.
Out of 100 removals of 3 randomly drawn words, 15 move the score back at least as much: p = 0.158.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# subscribed_b

Context: "{"user": "u-31", "subscribed": false}"
Question: "Is the user subscribed?"

## Answer

The model answers **no**: P(yes) = 6.4%, score m = z_yes − z_no = -4.48.

## Role of the context

Without context, the model would answer **no**: P(yes) = 25.5%, score -1.79.
So the model would already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.70, masking -3.26, toward no (established).
- Whole question: removal +4.31, masking -3.10, toward yes (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- ""," (context): removal -4.10, masking -2.08, toward no (established).
- "31" (context): removal -3.00, masking -3.05, toward no (established).
- "":" (context): removal -2.20, masking -0.87, toward no (established).
- """ (context): removal -1.48, masking -0.84, toward no (established).
- "subscribed" (context): removal -1.44, masking -1.65, toward no (established).
- "-" (context): removal -0.77, masking -2.08, toward no (established).
- """ (context): removal -0.68, masking -0.89, toward no (established).

Against the answer no:
- "subscribed" (question): removal +4.72, masking +5.24, toward yes (established).
- "?" (question): removal +1.77, masking +3.68, toward yes (established).
- "user" (question): removal +1.54, masking +2.26, toward yes (established).
- "Is" (question): removal +1.36, masking +2.72, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "user" (context): removal +2.87, masking -0.08, toward yes (uncertain).
- "false" (context): removal +2.05, masking -6.16, toward yes (uncertain).
- "}" (context): removal +1.74, masking -5.14, toward yes (uncertain).
- "":" (context): removal +1.55, masking -3.57, toward yes (uncertain).
- "{"" (context): removal -1.41, masking +1.36, toward no (uncertain).
- "the" (question): removal -1.18, masking +0.87, toward no (uncertain).
- "u" (context): removal +0.11, masking -1.13, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "",", "31", "":" makes the answer become yes (score +0.06). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("",", "31", "":") moves the score back by +4.54 toward the other answer; the sum of their individual weights is +9.29.
Out of 100 removals of 3 randomly drawn words, 5 move the score back at least as much: p = 0.059.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# cancel_a

Context: "Please cancel my subscription."
Question: "Does the customer want to cancel?"

## Answer

The model answers **yes**: P(yes) = 99.3%, score m = z_yes − z_no = +8.26.

## Role of the context

Without context, the model would answer **no**: P(yes) = 10.0%, score -3.65.
The context therefore flips the answer.

- Whole context: removal +11.92, masking +15.45, toward yes (established).
- Whole question: removal +0.34, masking +4.36, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "cancel" (context): removal +8.02, masking +1.55, toward yes (established).
- "subscription" (context): removal +5.65, masking +6.82, toward yes (established).
- "Does" (question): removal +1.81, masking +1.43, toward yes (established).
- "Please" (context): removal +0.88, masking +1.60, toward yes (established).
- "cancel" (question): removal +0.83, masking +10.82, toward yes (established).

Against the answer yes:
- "." (context): removal -1.20, masking -1.42, toward no (established).
- "want" (question): removal -1.01, masking -2.78, toward no (established).
- "to" (question): removal -0.93, masking -0.10, toward no (established).
- "customer" (question): removal -0.93, masking -0.64, toward no (established).
- "?" (question): removal -0.04, masking -1.7e-04, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal +0.52, masking -0.99, toward yes (uncertain).
- "my" (context): removal -0.19, masking +0.49, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "cancel", "subscription", the answer becomes no (score -0.43). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("cancel", "subscription", "Does") moves the score back by +10.70 toward the other answer; the sum of their individual weights is +15.47.
Out of 100 removals of 3 randomly drawn words, 6 move the score back at least as much: p = 0.069.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# cancel_b

Context: "Please renew my subscription."
Question: "Does the customer want to cancel?"

## Answer

The model answers **yes**: P(yes) = 55.2%, score m = z_yes − z_no = +0.35.

## Role of the context

Without context, the model would answer **no**: P(yes) = 10.0%, score -3.65.
The context therefore flips the answer.

- Whole context: removal +4.00, masking +7.53, toward yes (established).
- Whole question: removal -7.72, masking -8.26, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "subscription" (context): removal +4.04, masking +5.26, toward yes (established).
- "want" (question): removal +3.56, masking +12.10, toward yes (established).
- "customer" (question): removal +3.00, masking +3.91, toward yes (established).
- "to" (question): removal +2.08, masking +5.49, toward yes (established).
- "." (context): removal +0.19, masking +2.61, toward yes (established).
- "the" (question): removal +0.10, masking +3.73, toward yes (established).

Against the answer yes:
- "?" (question): removal -8.28, masking -6.33, toward no (established).
- "cancel" (question): removal -7.98, masking -5.95, toward no (established).
- "Please" (context): removal -4.75, masking -2.59, toward no (established).
- "my" (context): removal -4.75, masking -8.25, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Does" (question): removal -2.25, masking +4.30, toward no (uncertain).
- "renew" (context): removal +0.10, masking -6.37, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "subscription", the answer becomes no (score -3.69). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("subscription", "want", "customer") moves the score back by +0.84 toward the other answer; the sum of their individual weights is +10.60.
Out of 100 removals of 3 randomly drawn words, 26 move the score back at least as much: p = 0.267.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# payment_a

Context: "The payment was approved."
Question: "Was the payment approved?"

## Answer

The model answers **yes**: P(yes) = 98.9%, score m = z_yes − z_no = +7.56.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 85.7%, score +2.99.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.57, masking +10.23, toward yes (established).
- Whole question: removal +1.37, masking +6.21, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "approved" (context): removal +5.68, masking +4.19, toward yes (established).
- "payment" (context): removal +4.68, masking +6.09, toward yes (established).
- "approved" (question): removal +3.32, masking +4.56, toward yes (established).
- "payment" (question): removal +3.09, masking +2.53, toward yes (established).
- "was" (context): removal +2.30, masking +2.70, toward yes (established).
- "the" (question): removal +1.87, masking +1.64, toward yes (established).
- "?" (question): removal +0.08, masking +1.22, toward yes (established).
- "Was" (question): removal +0.08, masking +0.91, toward yes (established).

Against the answer yes:
- "." (context): removal -1.15, masking -1.10, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "The" (context): removal -0.39, masking +1.74, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "approved", "payment", "approved", the answer becomes no (score -3.58). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("approved", "payment", "approved") moves the score back by +11.14 toward the other answer; the sum of their individual weights is +13.68.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# payment_b

Context: "The payment was rejected."
Question: "Was the payment approved?"

## Answer

The model answers **no**: P(yes) = 0.8%, score m = z_yes − z_no = -7.98.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 85.7%, score +2.99.
The context therefore flips the answer.

- Whole context: removal -10.97, masking -5.30, toward no (established).
- Whole question: removal -6.75, masking -3.31, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "rejected" (context): removal -9.85, masking -11.35, toward no (established).
- "approved" (question): removal -6.51, masking -6.92, toward no (established).
- "payment" (question): removal -4.08, masking -1.47, toward no (established).
- "." (context): removal -3.53, masking -0.09, toward no (established).

Against the answer no:
- "?" (question): removal +0.06, masking +2.40, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "Was" (question): removal -4.16, masking +2.49, toward no (uncertain).
- "The" (context): removal -3.76, masking +1.33, toward no (uncertain).
- "was" (context): removal -1.88, masking +0.61, toward no (uncertain).
- "the" (question): removal -0.88, masking +7.33, toward no (uncertain).
- "payment" (context): removal -0.33, masking +1.85, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "rejected", the answer becomes yes (score +1.87). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("rejected", "approved", "payment") moves the score back by +7.86 toward the other answer; the sum of their individual weights is +20.44.
Out of 100 removals of 3 randomly drawn words, 18 move the score back at least as much: p = 0.188.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# weight_a

Context: "The box weighs 30 kg."
Question: "Does the box weigh more than 10 kg?"

## Answer

The model answers **no**: P(yes) = 47.7%, score m = z_yes − z_no = -0.15.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 88.8%, score +3.45.
So the context flips the answer.

- Whole context: removal -3.60, masking -3.06, toward no (established).
- Whole question: removal -5.73, masking -0.93, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "10" (question): removal -0.97, masking -2.58, toward no (established).
- "than" (question): removal -0.80, masking -1.18, toward no (established).
- "." (context): removal -0.75, masking -1.68, toward no (established).
- "Does" (question): removal -0.46, masking -0.55, toward no (established).
- "kg" (question): removal -0.42, masking -0.73, toward no (established).
- "the" (question): removal -0.41, masking -1.29, toward no (established).
- "weighs" (context): removal -0.35, masking -0.94, toward no (established).
- "weigh" (question): removal -0.33, masking -0.65, toward no (established).
- "kg" (context): removal -0.27, masking -0.62, toward no (established).
- "?" (question): removal -0.10, masking -0.64, toward no (established).
- "box" (context): removal -0.10, masking -0.91, toward no (established).
- "The" (context): removal -0.03, masking -0.02, toward no (established).

Against the answer no:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "30" (context): removal +0.38, masking -2.23, toward yes (uncertain).
- "box" (question): removal +0.17, masking -1.21, toward yes (uncertain).
- "more" (question): removal +0.04, masking -1.49, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "10" makes the answer become yes (score +0.82). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("10", "than", ".") moves the score back by +1.40 toward the other answer; the sum of their individual weights is +2.53.
Out of 100 removals of 3 randomly drawn words, 20 move the score back at least as much: p = 0.208.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# weight_b

Context: "The box weighs 3 kg."
Question: "Does the box weigh more than 10 kg?"

## Answer

The model answers **yes**: P(yes) = 71.8%, score m = z_yes − z_no = +1.56.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 88.8%, score +3.45.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.89, masking -1.35, toward no (established).
- Whole question: removal -4.40, masking -2.16, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Does" (question): removal +3.14, masking +2.58, toward yes (established).
- "box" (context): removal +1.61, masking +0.33, toward yes (established).
- "kg" (context): removal +1.36, masking +2.12, toward yes (established).
- "." (context): removal +1.30, masking +2.52, toward yes (established).
- "than" (question): removal +1.23, masking +0.03, toward yes (established).
- "weigh" (question): removal +1.22, masking +1.84, toward yes (established).
- "?" (question): removal +1.19, masking +1.97, toward yes (established).
- "kg" (question): removal +1.01, masking +1.80, toward yes (established).
- "box" (question): removal +0.43, masking +0.14, toward yes (established).
- "the" (question): removal +0.09, masking +2.02, toward yes (established).

Against the answer yes:
- "more" (question): removal -1.12, masking -2.27, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "3" (context): removal +2.10, masking -0.52, toward yes (uncertain).
- "The" (context): removal -0.95, masking +0.04, toward no (uncertain).
- "10" (question): removal +0.22, masking -0.78, toward yes (uncertain).
- "weighs" (context): removal -0.13, masking +1.43, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Does" makes the answer become no (score -1.58). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Does", "box", "kg") moves the score back by +5.16 toward the other answer; the sum of their individual weights is +6.11.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# train_a

Context: "The train is late."
Question: "Is the train late?"

## Answer

The model answers **yes**: P(yes) = 99.8%, score m = z_yes − z_no = +10.11.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 50.7%, score +0.05.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +10.06, masking +15.59, toward yes (established).
- Whole question: removal +4.36, masking +11.09, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "late" (context): removal +13.89, masking +8.44, toward yes (established).
- "late" (question): removal +9.70, masking +10.57, toward yes (established).
- "train" (context): removal +4.17, masking +3.17, toward yes (established).
- "train" (question): removal +3.68, masking +1.86, toward yes (established).
- "is" (context): removal +2.01, masking +6.46, toward yes (established).
- "Is" (question): removal +1.77, masking +2.25, toward yes (established).
- "The" (context): removal +1.74, masking +2.47, toward yes (established).
- "?" (question): removal +0.96, masking +4.15, toward yes (established).
- "the" (question): removal +0.09, masking +0.61, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -0.85, masking +0.90, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "late" makes the answer become no (score -3.78). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("late", "late", "train") moves the score back by +11.62 toward the other answer; the sum of their individual weights is +27.76.
Out of 100 removals of 3 randomly drawn words, 14 move the score back at least as much: p = 0.149.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# train_b

Context: "The train is early."
Question: "Is the train late?"

## Answer

The model answers **yes**: P(yes) = 67.5%, score m = z_yes − z_no = +1.22.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 50.7%, score +0.05.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +1.17, masking +6.70, toward yes (established).
- Whole question: removal -5.48, masking +2.17, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "the" (question): removal +0.99, masking +4.16, toward yes (established).

Against the answer yes:
- "train" (context): removal -1.48, masking -1.63, toward no (established).
- "is" (context): removal -0.92, masking -1.33, toward no (established).
- "train" (question): removal -0.64, masking -2.31, toward no (established).
- "?" (question): removal -0.54, masking -1.69, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "early" (context): removal +5.00, masking -0.45, toward yes (uncertain).
- "late" (question): removal -1.06, masking +3.27, toward no (uncertain).
- "." (context): removal -0.61, masking +1.07, toward no (uncertain).
- "The" (context): removal -0.39, masking +2.31, toward no (uncertain).
- "Is" (question): removal -0.10, masking +4.29, toward no (uncertain).

## Flip

Removing the 1 words that support the answer ("the") does not change it (final score +0.22).

## Ranking check

Removing the 1 heaviest words together ("the") moves the score back by +0.99 toward the other answer; the sum of their individual weights is +0.99.
Out of 100 removals of 1 randomly drawn words, 16 move the score back at least as much: p = 0.168.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# pet_a

Context: "Tom has a dog."
Question: "Does Tom have a dog?"

## Answer

The model answers **yes**: P(yes) = 98.3%, score m = z_yes − z_no = +6.81.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.0%, score +4.92.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +1.89, masking +1.99, toward yes (established).
- Whole question: removal +2.21, masking +5.89, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "dog" (context): removal +2.31, masking +3.38, toward yes (established).
- "dog" (question): removal +2.05, masking +2.82, toward yes (established).
- "has" (context): removal +1.97, masking +4.40, toward yes (established).
- "Tom" (context): removal +1.33, masking +4.32, toward yes (established).
- "a" (context): removal +1.28, masking +1.59, toward yes (established).
- "a" (question): removal +0.58, masking +0.42, toward yes (established).
- "Tom" (question): removal +0.42, masking +5.55, toward yes (established).
- "have" (question): removal +0.07, masking +5.02, toward yes (established).

Against the answer yes:
- "." (context): removal -0.76, masking -1.31, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "Does" (question): removal -0.72, masking +10.26, toward no (uncertain).
- "?" (question): removal -0.36, masking +1.44, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "dog", "dog", "has", the answer becomes no (score -0.75). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("dog", "dog", "has") moves the score back by +7.56 toward the other answer; the sum of their individual weights is +6.33.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# pet_b

Context: "Tom has a cat."
Question: "Does Tom have a dog?"

## Answer

The model answers **yes**: P(yes) = 67.6%, score m = z_yes − z_no = +1.22.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.0%, score +4.92.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -3.70, masking -3.59, toward no (established).
- Whole question: removal -4.50, masking +0.44, toward no (uncertain).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "a" (question): removal +3.48, masking +4.00, toward yes (established).
- "has" (context): removal +1.94, masking +1.84, toward yes (established).
- "have" (question): removal +0.74, masking +3.52, toward yes (established).
- "Tom" (context): removal +0.60, masking +1.55, toward yes (established).

Against the answer yes:
- "dog" (question): removal -4.73, masking -3.47, toward no (established).
- "cat" (context): removal -3.27, masking -2.21, toward no (established).
- "?" (question): removal -0.34, masking -0.47, toward no (established).
- "." (context): removal -0.08, masking -1.64, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "a" (context): removal +0.62, masking -1.93, toward yes (uncertain).
- "Tom" (question): removal -0.23, masking +4.42, toward no (uncertain).
- "Does" (question): removal -0.21, masking +4.13, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "a", the answer becomes no (score -2.26). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("a", "has", "have") moves the score back by +7.37 toward the other answer; the sum of their individual weights is +6.17.
Out of 100 removals of 3 randomly drawn words, 1 moves the score back at least as much: p = 0.020.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# rain_a

Context: "It is raining in Oslo."
Question: "Is it raining in Oslo?"

## Answer

The model answers **yes**: P(yes) = 99.3%, score m = z_yes − z_no = +8.20.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.9%, score +4.06.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.14, masking +6.48, toward yes (established).
- Whole question: removal +1.42, masking +6.38, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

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
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "it" (question): removal -0.91, masking +1.10, toward no (uncertain).
- "." (context): removal -0.76, masking +2.17, toward no (uncertain).
- "?" (question): removal -0.25, masking +2.80, toward no (uncertain).
- "in" (context): removal -0.01, masking +1.61, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "raining" makes the answer become no (score -1.35). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("raining", "in", "raining") moves the score back by +2.56 toward the other answer; the sum of their individual weights is +15.89.
Out of 100 removals of 3 randomly drawn words, 57 move the score back at least as much: p = 0.574.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# rain_b

Context: "It is snowing in Oslo."
Question: "Is it raining in Oslo?"

## Answer

The model answers **yes**: P(yes) = 98.1%, score m = z_yes − z_no = +6.53.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.9%, score +4.06.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.48, masking +4.81, toward yes (established).
- Whole question: removal -1.71, masking +5.41, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "snowing" (context): removal +7.89, masking +8.05, toward yes (established).
- "It" (context): removal +2.53, masking +0.15, toward yes (established).
- "Oslo" (question): removal +1.68, masking +2.32, toward yes (established).
- "in" (context): removal +0.11, masking +1.15, toward yes (established).

Against the answer yes:
- "raining" (question): removal -2.16, masking -0.52, toward no (established).
- "." (context): removal -0.39, masking -0.14, toward no (established).
- "Is" (question): removal -0.26, masking -1.10, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "in" (question): removal +1.55, masking -0.25, toward yes (uncertain).
- "it" (question): removal -1.14, masking +1.32, toward no (uncertain).
- "is" (context): removal -0.46, masking +1.83, toward no (uncertain).
- "Oslo" (context): removal +0.42, masking -0.39, toward yes (uncertain).
- "?" (question): removal +0.32, masking -0.13, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "snowing" makes the answer become no (score -1.35). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("snowing", "It", "Oslo") moves the score back by +9.54 toward the other answer; the sum of their individual weights is +12.10.
Out of 100 removals of 3 randomly drawn words, 6 move the score back at least as much: p = 0.069.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# flight_a

Context: "{"flight": "LH-400", "status": "delayed"}"
Question: "Is the flight delayed?"

## Answer

The model answers **yes**: P(yes) = 99.9%, score m = z_yes − z_no = +11.36.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 74.1%, score +1.75.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +9.61, masking +12.35, toward yes (established).
- Whole question: removal +9.44, masking +11.03, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "delayed" (context): removal +13.32, masking +12.69, toward yes (established).
- "status" (context): removal +10.30, masking +4.34, toward yes (established).
- "delayed" (question): removal +7.89, masking +10.14, toward yes (established).
- "flight" (context): removal +2.91, masking +1.10, toward yes (established).
- "flight" (question): removal +2.69, masking +1.94, toward yes (established).
- "Is" (question): removal +2.63, masking +4.89, toward yes (established).
- "?" (question): removal +1.84, masking +4.77, toward yes (established).
- "LH" (context): removal +1.37, masking +0.93, toward yes (established).
- """ (context): removal +0.52, masking +2.70, toward yes (established).
- "":" (context): removal +0.30, masking +2.21, toward yes (established).
- "{"" (context): removal +0.21, masking +1.75, toward yes (established).
- "}" (context): removal +0.18, masking +3.85, toward yes (established).
- "400" (context): removal +0.18, masking +1.14, toward yes (established).
- """ (context): removal +0.12, masking +0.68, toward yes (established).
- """ (context): removal +0.03, masking +3.25, toward yes (established).
- "-" (context): removal +0.01, masking +2.16, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "the" (question): removal -1.10, masking +1.49, toward no (uncertain).
- "":" (context): removal -0.89, masking +5.13, toward no (uncertain).
- ""," (context): removal -0.78, masking +1.97, toward no (uncertain).
- """ (context): removal -0.33, masking +3.13, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "delayed", the answer becomes no (score -1.96). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("delayed", "status", "delayed") moves the score back by +12.57 toward the other answer; the sum of their individual weights is +31.51.
Out of 100 removals of 3 randomly drawn words, 14 move the score back at least as much: p = 0.149.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# flight_b

Context: "{"flight": "LH-400", "status": "boarding"}"
Question: "Is the flight delayed?"

## Answer

The model answers **no**: P(yes) = 32.4%, score m = z_yes − z_no = -1.23.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 74.1%, score +1.75.
The context therefore flips the answer.

- Whole context: removal -2.98, masking -0.24, toward no (established).
- Whole question: removal -3.19, masking -1.72, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "delayed" (question): removal -7.17, masking -1.82, toward no (established).
- "flight" (question): removal -4.12, masking -3.09, toward no (established).
- """ (context): removal -2.35, masking -1.44, toward no (established).
- ""," (context): removal -1.71, masking -1.03, toward no (established).
- "400" (context): removal -1.01, masking -0.50, toward no (established).
- "?" (question): removal -0.79, masking -0.68, toward no (established).
- "{"" (context): removal -0.77, masking -1.42, toward no (established).
- """ (context): removal -0.34, masking -0.15, toward no (established).
- "":" (context): removal -0.17, masking -0.90, toward no (established).
- "}" (context): removal -0.03, masking -0.94, toward no (established).

Against the answer no:
- "Is" (question): removal +2.64, masking +0.97, toward yes (established).
- """ (context): removal +2.13, masking +0.14, toward yes (established).
- "status" (context): removal +2.10, masking +3.09, toward yes (established).
- "boarding" (context): removal +0.74, masking +0.11, toward yes (established).
- "LH" (context): removal +0.39, masking +0.04, toward yes (established).
- "the" (question): removal +0.30, masking +0.74, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- """ (context): removal +0.79, masking -0.17, toward yes (uncertain).
- "-" (context): removal -0.71, masking +0.38, toward no (uncertain).
- "":" (context): removal -0.55, masking +0.48, toward no (uncertain).
- "flight" (context): removal -0.24, masking +0.46, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "delayed", the answer becomes yes (score +5.95). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("delayed", "flight", """) moves the score back by +5.27 toward the other answer; the sum of their individual weights is +13.64.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# allergy_a

Context: "Mia is allergic to eggs."
Question: "Is Mia allergic to eggs?"

## Answer

The model answers **yes**: P(yes) = 99.6%, score m = z_yes − z_no = +9.21.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 69.5%, score +1.37.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +7.84, masking +8.40, toward yes (established).
- Whole question: removal +7.67, masking +4.58, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "eggs" (context): removal +7.12, masking +3.87, toward yes (established).
- "eggs" (question): removal +6.68, masking +6.39, toward yes (established).
- "allergic" (context): removal +4.77, masking +0.83, toward yes (established).
- "Is" (question): removal +3.26, masking +3.70, toward yes (established).
- "Mia" (context): removal +2.96, masking +3.65, toward yes (established).
- "allergic" (question): removal +2.85, masking +0.38, toward yes (established).
- "is" (context): removal +2.56, masking +1.22, toward yes (established).
- "to" (context): removal +1.64, masking +2.95, toward yes (established).
- "to" (question): removal +1.14, masking +3.39, toward yes (established).
- "." (context): removal +0.98, masking +2.47, toward yes (established).
- "?" (question): removal +0.91, masking +5.55, toward yes (established).
- "Mia" (question): removal +0.26, masking +2.23, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

None: for each word, the two references agree or the effect is zero.

## Flip

Removing, from heaviest to lightest, "eggs", "eggs", "allergic", the answer becomes no (score -2.82). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("eggs", "eggs", "allergic") moves the score back by +12.03 toward the other answer; the sum of their individual weights is +18.57.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# allergy_b

Context: "Mia is allergic to milk."
Question: "Is Mia allergic to eggs?"

## Answer

The model answers **no**: P(yes) = 7.5%, score m = z_yes − z_no = -4.19.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 69.5%, score +1.37.
The context therefore flips the answer.

- Whole context: removal -5.56, masking -5.00, toward no (established).
- Whole question: removal -7.99, masking -9.28, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "eggs" (question): removal -9.45, masking -8.34, toward no (established).
- "milk" (context): removal -6.28, masking -9.53, toward no (established).
- "to" (context): removal -3.64, masking -3.73, toward no (established).
- "allergic" (context): removal -3.48, masking -3.12, toward no (established).
- "allergic" (question): removal -2.85, masking -2.79, toward no (established).
- "is" (context): removal -1.44, masking -2.29, toward no (established).
- "to" (question): removal -0.68, masking -1.69, toward no (established).
- "?" (question): removal -0.19, masking -0.87, toward no (established).

Against the answer no:
- "Is" (question): removal +1.88, masking +0.84, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Mia" (question): removal -1.96, masking +0.45, toward no (uncertain).
- "Mia" (context): removal +1.77, masking -1.85, toward yes (uncertain).
- "." (context): removal +0.37, masking -1.77, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "eggs", the answer becomes yes (score +5.26). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("eggs", "milk", "to") moves the score back by +5.30 toward the other answer; the sum of their individual weights is +19.37.
Out of 100 removals of 3 randomly drawn words, 25 move the score back at least as much: p = 0.257.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# charging_a

Context: "{"device": "phone", "charging": true}"
Question: "Is the phone charging?"

## Answer

The model answers **yes**: P(yes) = 96.1%, score m = z_yes − z_no = +5.33.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 76.7%, score +1.98.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.34, masking +6.94, toward yes (established).
- Whole question: removal +1.98, masking +5.75, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "device" (context): removal +5.46, masking +5.21, toward yes (established).
- "charging" (context): removal +5.36, masking +5.36, toward yes (established).
- "charging" (question): removal +4.24, masking +1.69, toward yes (established).
- "phone" (question): removal +3.65, masking +0.47, toward yes (established).
- "true" (context): removal +2.63, masking +0.73, toward yes (established).
- "phone" (context): removal +2.14, masking +1.09, toward yes (established).
- "":" (context): removal +1.24, masking +2.54, toward yes (established).
- ""," (context): removal +1.15, masking +1.44, toward yes (established).
- "":" (context): removal +0.09, masking +0.33, toward yes (established).
- "the" (question): removal +0.04, masking +2.91, toward yes (established).

Against the answer yes:
- "}" (context): removal -0.32, masking -0.04, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Is" (question): removal +2.79, masking -0.52, toward yes (uncertain).
- """ (context): removal -1.75, masking +0.82, toward no (uncertain).
- "{"" (context): removal -1.26, masking +3.86, toward no (uncertain).
- """ (context): removal -0.73, masking +3.20, toward no (uncertain).
- "?" (question): removal -0.45, masking +0.62, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "device", the answer becomes no (score -0.13). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("device", "charging", "charging") moves the score back by +6.70 toward the other answer; the sum of their individual weights is +15.05.
Out of 100 removals of 3 randomly drawn words, 19 move the score back at least as much: p = 0.198.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# charging_b

Context: "{"device": "phone", "charging": false}"
Question: "Is the phone charging?"

## Answer

The model answers **no**: P(yes) = 7.9%, score m = z_yes − z_no = -4.09.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 76.7%, score +1.98.
The context therefore flips the answer.

- Whole context: removal -6.07, masking -2.47, toward no (established).
- Whole question: removal -6.58, masking -4.12, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "false" (context): removal -6.78, masking -8.68, toward no (established).
- "the" (question): removal -3.95, masking -2.13, toward no (established).
- "charging" (question): removal -3.74, masking -4.78, toward no (established).
- "Is" (question): removal -2.80, masking -6.43, toward no (established).
- "?" (question): removal -2.42, masking -2.23, toward no (established).
- "":" (context): removal -2.19, masking -1.55, toward no (established).
- "}" (context): removal -1.87, masking -6.69, toward no (established).
- "charging" (context): removal -1.79, masking -2.46, toward no (established).
- """ (context): removal -1.67, masking -5.01, toward no (established).
- "phone" (context): removal -1.45, masking -0.40, toward no (established).
- """ (context): removal -0.98, masking -2.26, toward no (established).
- "{"" (context): removal -0.64, masking -2.77, toward no (established).
- ""," (context): removal -0.27, masking -3.00, toward no (established).

Against the answer no:
- "device" (context): removal +1.70, masking +1.73, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "":" (context): removal +1.03, masking -7.15, toward yes (uncertain).
- "phone" (question): removal -0.99, masking +1.69, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "false", the answer becomes yes (score +2.70). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("false", "the", "charging") moves the score back by +5.08 toward the other answer; the sum of their individual weights is +14.48.
Out of 100 removals of 3 randomly drawn words, 33 move the score back at least as much: p = 0.337.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# test_result_a

Context: "The test result is positive."
Question: "Is the test result positive?"

## Answer

The model answers **yes**: P(yes) = 98.6%, score m = z_yes − z_no = +7.07.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 76.2%, score +1.94.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +5.13, masking +7.58, toward yes (established).
- Whole question: removal +3.66, masking +6.19, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "positive" (context): removal +5.57, masking +7.90, toward yes (established).
- "positive" (question): removal +5.25, masking +7.39, toward yes (established).
- "is" (context): removal +2.52, masking +5.30, toward yes (established).
- "The" (context): removal +1.74, masking +4.45, toward yes (established).
- "test" (question): removal +0.32, masking +0.15, toward yes (established).
- "the" (question): removal +0.15, masking +1.70, toward yes (established).
- "result" (question): removal +0.06, masking +2.46, toward yes (established).

Against the answer yes:
- "." (context): removal -0.51, masking -0.73, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "result" (context): removal -1.39, masking +3.45, toward no (uncertain).
- "test" (context): removal -0.63, masking +2.40, toward no (uncertain).
- "Is" (question): removal -0.25, masking +0.85, toward no (uncertain).
- "?" (question): removal -0.12, masking +1.80, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "positive", "positive", "is", "The", "test" makes the answer become no (score -0.59). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("positive", "positive", "is") moves the score back by +3.46 toward the other answer; the sum of their individual weights is +13.34.
Out of 100 removals of 3 randomly drawn words, 49 move the score back at least as much: p = 0.495.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# test_result_b

Context: "The test result is negative."
Question: "Is the test result positive?"

## Answer

The model answers **no**: P(yes) = 0.4%, score m = z_yes − z_no = -9.02.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 76.2%, score +1.94.
So the context flips the answer.

- Whole context: removal -10.96, masking -8.51, toward no (established).
- Whole question: removal -8.90, masking -8.48, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "negative" (context): removal -10.51, masking -8.19, toward no (established).
- "positive" (question): removal -9.20, masking -6.56, toward no (established).
- "test" (question): removal -8.09, masking -4.21, toward no (established).
- "test" (context): removal -6.54, masking -7.43, toward no (established).
- "?" (question): removal -5.95, masking -5.74, toward no (established).
- "Is" (question): removal -5.54, masking -1.55, toward no (established).
- "is" (context): removal -4.86, masking -9.26, toward no (established).
- "." (context): removal -4.73, masking -4.76, toward no (established).
- "result" (question): removal -4.26, masking -6.72, toward no (established).
- "The" (context): removal -3.80, masking -6.31, toward no (established).
- "the" (question): removal -1.79, masking -2.07, toward no (established).
- "result" (context): removal -1.56, masking -4.10, toward no (established).

Against the answer no:
- no words.

## Uncertain elements

None: for each word, the two references agree or the effect is zero.

## Flip

Removing, from heaviest to lightest, "negative" makes the answer become yes (score +1.50). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("negative", "positive", "test") moves the score back by +7.84 toward the other answer; the sum of their individual weights is +27.81.
Out of 100 removals of 3 randomly drawn words, 77 move the score back at least as much: p = 0.772.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# coin_a

Context: "The coin landed on heads."
Question: "Did the coin land on heads?"

## Answer

The model answers **yes**: P(yes) = 98.7%, score m = z_yes − z_no = +7.27.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 90.4%, score +3.74.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.53, masking +6.90, toward yes (established).
- Whole question: removal +1.30, masking +5.85, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "heads" (context): removal +5.32, masking +5.80, toward yes (established).
- "heads" (question): removal +4.35, masking +14.56, toward yes (established).
- "coin" (context): removal +2.59, masking +1.55, toward yes (established).
- "landed" (context): removal +2.47, masking +0.78, toward yes (established).
- "Did" (question): removal +2.44, masking +2.02, toward yes (established).
- "on" (question): removal +1.78, masking +10.80, toward yes (established).
- "land" (question): removal +1.77, masking +2.01, toward yes (established).
- "on" (context): removal +1.30, masking +10.22, toward yes (established).
- "coin" (question): removal +0.77, masking +3.28, toward yes (established).
- "the" (question): removal +0.62, masking +5.49, toward yes (established).
- "The" (context): removal +0.31, masking +0.31, toward yes (established).
- "?" (question): removal +0.27, masking +5.93, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -0.36, masking +7.95, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "heads", "heads", "coin", the answer becomes no (score -0.28). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("heads", "heads", "coin") moves the score back by +7.55 toward the other answer; the sum of their individual weights is +12.26.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# coin_b

Context: "The coin landed on tails."
Question: "Did the coin land on heads?"

## Answer

The model answers **yes**: P(yes) = 91.3%, score m = z_yes − z_no = +3.92.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 90.4%, score +3.74.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.18, masking +3.55, toward yes (established).
- Whole question: removal -1.85, masking +2.39, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "tails" (context): removal +1.97, masking +2.46, toward yes (established).
- "landed" (context): removal +1.11, masking +0.56, toward yes (established).
- "heads" (question): removal +0.65, masking +10.21, toward yes (established).
- "land" (question): removal +0.36, masking +1.40, toward yes (established).
- "on" (question): removal +0.26, masking +8.49, toward yes (established).
- "the" (question): removal +0.19, masking +1.80, toward yes (established).
- "coin" (context): removal +0.15, masking +0.71, toward yes (established).
- "?" (question): removal +0.13, masking +7.63, toward yes (established).

Against the answer yes:
- "The" (context): removal -1.64, masking -2.18, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "on" (context): removal -1.31, masking +6.10, toward no (uncertain).
- "." (context): removal -0.43, masking +1.98, toward no (uncertain).
- "coin" (question): removal -0.32, masking +0.40, toward no (uncertain).
- "Did" (question): removal -0.01, masking +0.27, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "tails", "landed", "heads", "land", "on", "the", "coin", the answer becomes no (score -1.30). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("tails", "landed", "heads") moves the score back by +3.57 toward the other answer; the sum of their individual weights is +3.73.
Out of 100 removals of 3 randomly drawn words, 15 move the score back at least as much: p = 0.158.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# login_a

Context: "{"user": "k-7", "login": "ok"}"
Question: "Did the login succeed?"

## Answer

The model answers **yes**: P(yes) = 93.2%, score m = z_yes − z_no = +4.35.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 82.2%, score +2.55.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +1.80, masking +2.02, toward yes (established).
- Whole question: removal +9.09, masking +5.42, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "login" (question): removal +5.07, masking +3.52, toward yes (established).
- "k" (context): removal +4.95, masking +1.39, toward yes (established).
- "ok" (context): removal +3.21, masking +4.43, toward yes (established).
- "-" (context): removal +2.53, masking +3.41, toward yes (established).
- "}" (context): removal +2.49, masking +2.42, toward yes (established).
- "the" (question): removal +1.77, masking +1.05, toward yes (established).
- "Did" (question): removal +1.68, masking +0.83, toward yes (established).
- "{"" (context): removal +1.21, masking +2.57, toward yes (established).
- "succeed" (question): removal +1.11, masking +3.36, toward yes (established).
- """ (context): removal +1.06, masking +0.76, toward yes (established).
- "?" (question): removal +0.58, masking +0.50, toward yes (established).
- """ (context): removal +0.32, masking +5.36, toward yes (established).
- """ (context): removal +0.22, masking +1.29, toward yes (established).

Against the answer yes:
- "":" (context): removal -3.20, masking -1.57, toward no (established).
- ""," (context): removal -0.66, masking -0.60, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- """ (context): removal -4.05, masking +2.39, toward no (uncertain).
- "login" (context): removal +2.64, masking -1.39, toward yes (uncertain).
- "7" (context): removal -0.37, masking +2.10, toward no (uncertain).
- "user" (context): removal +0.23, masking -0.50, toward yes (uncertain).
- "":" (context): removal +0.10, masking -0.70, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "login", the answer becomes no (score -0.72). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("login", "k", "ok") moves the score back by +13.60 toward the other answer; the sum of their individual weights is +13.23.
Out of 100 removals of 3 randomly drawn words, 0 move the score back at least as much: p = 0.010.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# login_b

Context: "{"user": "k-7", "login": "error"}"
Question: "Did the login succeed?"

## Answer

The model answers **no**: P(yes) = 0.5%, score m = z_yes − z_no = -8.71.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 82.2%, score +2.55.
The context therefore flips the answer.

- Whole context: removal -11.26, masking -11.04, toward no (established).
- Whole question: removal -3.75, masking -7.46, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "error" (context): removal -9.85, masking -8.64, toward no (established).
- "login" (context): removal -5.84, masking -4.92, toward no (established).
- "succeed" (question): removal -4.48, masking -6.41, toward no (established).
- "login" (question): removal -4.22, masking -4.18, toward no (established).
- "Did" (question): removal -3.75, masking -5.42, toward no (established).
- """ (context): removal -2.31, masking -1.27, toward no (established).
- "":" (context): removal -2.27, masking -11.76, toward no (established).
- """ (context): removal -1.91, masking -3.69, toward no (established).
- "}" (context): removal -1.65, masking -0.42, toward no (established).
- "?" (question): removal -0.15, masking -2.39, toward no (established).

Against the answer no:
- "k" (context): removal +5.19, masking +2.59, toward yes (established).
- ""," (context): removal +3.61, masking +4.73, toward yes (established).
- "user" (context): removal +1.87, masking +1.31, toward yes (established).
- "-" (context): removal +1.25, masking +1.74, toward yes (established).
- """ (context): removal +0.22, masking +2.21, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "{"" (context): removal +5.52, masking -0.73, toward yes (uncertain).
- "":" (context): removal -1.05, masking +2.41, toward no (uncertain).
- "the" (question): removal +0.73, masking -5.37, toward yes (uncertain).
- "7" (context): removal +0.56, masking -1.01, toward yes (uncertain).
- """ (context): removal +6.6e-03, masking -1.89, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "error", the answer becomes yes (score +1.14). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("error", "login", "succeed") moves the score back by +6.09 toward the other answer; the sum of their individual weights is +20.17.
Out of 100 removals of 3 randomly drawn words, 29 move the score back at least as much: p = 0.297.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# refund_a

Context: "The ticket can be refunded."
Question: "Can the ticket be refunded?"

## Answer

The model answers **yes**: P(yes) = 97.7%, score m = z_yes − z_no = +6.25.

## Role of the context

Without context, the model would answer **no**: P(yes) = 34.0%, score -1.10.
So the context flips the answer.

- Whole context: removal +7.36, masking +9.80, toward yes (established).
- Whole question: removal +6.53, masking +8.83, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "ticket" (context): removal +5.68, masking +3.33, toward yes (established).
- "refunded" (context): removal +5.41, masking +6.85, toward yes (established).
- "can" (context): removal +2.35, masking +2.96, toward yes (established).
- "Can" (question): removal +2.17, masking +3.32, toward yes (established).
- "ticket" (question): removal +1.99, masking +3.66, toward yes (established).
- "refunded" (question): removal +1.69, masking +6.07, toward yes (established).
- "be" (question): removal +1.27, masking +1.38, toward yes (established).
- "the" (question): removal +0.78, masking +0.73, toward yes (established).

Against the answer yes:
- "." (context): removal -0.84, masking -0.34, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "be" (context): removal -2.33, masking +0.28, toward no (uncertain).
- "The" (context): removal -0.27, masking +4.03, toward no (uncertain).
- "?" (question): removal -6.4e-03, masking +1.24, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "ticket", "refunded" makes the answer become no (score -3.53). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("ticket", "refunded", "can") moves the score back by +12.27 toward the other answer; the sum of their individual weights is +13.44.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# refund_b

Context: "The ticket cannot be refunded."
Question: "Can the ticket be refunded?"

## Answer

The model answers **no**: P(yes) = 5.0%, score m = z_yes − z_no = -4.91.

## Role of the context

Without context, the model would answer **no**: P(yes) = 34.0%, score -1.10.
So the model would already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -3.81, masking -1.36, toward no (established).
- Whole question: removal -8.29, masking -4.60, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "cannot" (context): removal -8.81, masking -8.20, toward no (established).
- "refunded" (question): removal -4.72, masking -6.35, toward no (established).
- "be" (question): removal -4.72, masking -3.98, toward no (established).
- "Can" (question): removal -4.63, masking -3.74, toward no (established).
- "be" (context): removal -2.41, masking -4.20, toward no (established).
- "refunded" (context): removal -1.04, masking -1.59, toward no (established).

Against the answer no:
- "ticket" (context): removal +0.06, masking +0.43, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "The" (context): removal -2.94, masking +0.99, toward no (uncertain).
- "the" (question): removal +1.32, masking -0.96, toward yes (uncertain).
- "?" (question): removal +0.76, masking -1.51, toward yes (uncertain).
- "." (context): removal -0.30, masking +1.18, toward no (uncertain).
- "ticket" (question): removal +0.16, masking -1.84, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "cannot" makes the answer become yes (score +3.90). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("cannot", "refunded", "be") moves the score back by +5.89 toward the other answer; the sum of their individual weights is +18.26.
Out of 100 removals of 3 randomly drawn words, 25 move the score back at least as much: p = 0.257.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# ask_color_a

Context: "The car is red."
Question: "Is the car red?"

## Answer

The model answers **yes**: P(yes) = 99.6%, score m = z_yes − z_no = +9.27.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.6%, score +5.12.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.16, masking +6.67, toward yes (established).
- Whole question: removal +2.36, masking +7.99, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "red" (context): removal +5.26, masking +5.78, toward yes (established).
- "red" (question): removal +4.12, masking +8.48, toward yes (established).
- "car" (context): removal +3.19, masking +1.79, toward yes (established).
- "is" (context): removal +1.70, masking +5.20, toward yes (established).
- "car" (question): removal +1.31, masking +4.93, toward yes (established).
- "?" (question): removal +1.12, masking +4.56, toward yes (established).
- "Is" (question): removal +0.92, masking +1.04, toward yes (established).
- "." (context): removal +0.26, masking +1.29, toward yes (established).
- "the" (question): removal +0.05, masking +1.17, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "The" (context): removal -0.31, masking +0.41, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "red", "red", "car", the answer becomes no (score -0.59). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("red", "red", "car") moves the score back by +9.87 toward the other answer; the sum of their individual weights is +12.56.
Out of 100 removals of 3 randomly drawn words, 4 move the score back at least as much: p = 0.050.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# ask_color_b

Context: "The car is red."
Question: "Is the car blue?"

## Answer

The model answers **yes**: P(yes) = 66.3%, score m = z_yes − z_no = +1.13.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 60.8%, score +0.73.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.40, masking +1.24, toward yes (established).
- Whole question: removal -5.79, masking -0.16, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "car" (context): removal +2.95, masking +0.23, toward yes (established).
- "is" (context): removal +2.52, masking +1.18, toward yes (established).
- "red" (context): removal +1.59, masking +3.53, toward yes (established).
- "?" (question): removal +1.44, masking +1.03, toward yes (established).
- "Is" (question): removal +1.25, masking +4.41, toward yes (established).
- "." (context): removal +0.34, masking +1.26, toward yes (established).

Against the answer yes:
- "The" (context): removal -1.43, masking -3.23, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "blue" (question): removal -4.03, masking +0.33, toward no (uncertain).
- "the" (question): removal -1.62, masking +4.14, toward no (uncertain).
- "car" (question): removal -0.37, masking +2.75, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "car", the answer becomes no (score -1.83). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("car", "is", "red") moves the score back by +2.13 toward the other answer; the sum of their individual weights is +7.07.
Out of 100 removals of 3 randomly drawn words, 22 move the score back at least as much: p = 0.228.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# ask_language_a

Context: "Leo speaks Spanish."
Question: "Does Leo speak Spanish?"

## Answer

The model answers **yes**: P(yes) = 99.0%, score m = z_yes − z_no = +7.71.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 77.6%, score +2.07.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +5.64, masking +6.62, toward yes (established).
- Whole question: removal +0.51, masking +5.06, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Spanish" (context): removal +5.97, masking +5.08, toward yes (established).
- "speaks" (context): removal +4.83, masking +6.97, toward yes (established).
- "speak" (question): removal +4.33, masking +2.88, toward yes (established).
- "Spanish" (question): removal +2.88, masking +0.56, toward yes (established).
- "Does" (question): removal +2.20, masking +2.10, toward yes (established).
- "Leo" (context): removal +2.01, masking +5.29, toward yes (established).
- "?" (question): removal +0.13, masking +4.65, toward yes (established).
- "." (context): removal +0.06, masking +1.54, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Leo" (question): removal +0.13, masking -1.11, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Spanish", "speaks", "speak", the answer becomes no (score -4.83). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Spanish", "speaks", "speak") moves the score back by +12.54 toward the other answer; the sum of their individual weights is +15.13.
Out of 100 removals of 3 randomly drawn words, 1 moves the score back at least as much: p = 0.020.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# ask_language_b

Context: "Leo speaks Spanish."
Question: "Does Leo speak German?"

## Answer

The model answers **no**: P(yes) = 2.6%, score m = z_yes − z_no = -6.05.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 66.8%, score +1.16.
The context therefore flips the answer.

- Whole context: removal -7.22, masking -6.79, toward no (established).
- Whole question: removal -13.25, masking -8.70, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "German" (question): removal -10.88, masking -13.20, toward no (established).
- "Spanish" (context): removal -9.56, masking -8.42, toward no (established).
- "Leo" (question): removal -6.39, masking -5.44, toward no (established).
- "speaks" (context): removal -3.09, masking -4.35, toward no (established).
- "Leo" (context): removal -2.10, masking -2.53, toward no (established).
- "speak" (question): removal -1.93, masking -2.67, toward no (established).
- "." (context): removal -0.26, masking -6.63, toward no (established).

Against the answer no:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -3.58, masking +0.40, toward no (uncertain).
- "Does" (question): removal +2.42, masking -0.51, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "German", the answer becomes yes (score +4.82). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("German", "Spanish", "Leo") moves the score back by +11.22 toward the other answer; the sum of their individual weights is +26.83.
Out of 100 removals of 3 randomly drawn words, 10 move the score back at least as much: p = 0.109.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# ask_office_a

Context: "{"employee": "E-55", "office": "Berlin"}"
Question: "Is the office in Berlin?"

## Answer

The model answers **yes**: P(yes) = 89.9%, score m = z_yes − z_no = +3.63.

## Role of the context

Without context, the model would answer **no**: P(yes) = 49.0%, score -0.06.
The context therefore flips the answer.

- Whole context: removal +3.70, masking +4.14, toward yes (established).
- Whole question: removal +8.01, masking +5.70, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Berlin" (context): removal +7.71, masking +5.77, toward yes (established).
- "Is" (question): removal +4.06, masking +2.30, toward yes (established).
- "employee" (context): removal +2.34, masking +0.89, toward yes (established).
- "Berlin" (question): removal +2.31, masking +2.94, toward yes (established).
- "office" (context): removal +2.01, masking +1.46, toward yes (established).
- "office" (question): removal +1.90, masking +0.64, toward yes (established).
- "":" (context): removal +1.87, masking +0.99, toward yes (established).
- "?" (question): removal +1.55, masking +6.92, toward yes (established).
- "E" (context): removal +1.44, masking +0.23, toward yes (established).
- "}" (context): removal +1.14, masking +2.20, toward yes (established).
- "the" (question): removal +0.38, masking +0.07, toward yes (established).
- "55" (context): removal +0.22, masking +0.55, toward yes (established).

Against the answer yes:
- "{"" (context): removal -1.21, masking -0.24, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- """ (context): removal -1.44, masking +5.40, toward no (uncertain).
- "-" (context): removal -0.83, masking +0.93, toward no (uncertain).
- ""," (context): removal -0.82, masking +1.21, toward no (uncertain).
- "":" (context): removal +0.68, masking -0.98, toward yes (uncertain).
- """ (context): removal -0.25, masking +0.21, toward no (uncertain).
- """ (context): removal -0.20, masking +7.50, toward no (uncertain).
- """ (context): removal +0.07, masking -0.20, toward yes (uncertain).
- "in" (question): removal -0.06, masking +3.74, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Berlin", the answer becomes no (score -4.08). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Berlin", "Is", "employee") moves the score back by +8.94 toward the other answer; the sum of their individual weights is +14.11.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# ask_office_b

Context: "{"employee": "E-55", "office": "Berlin"}"
Question: "Is the office in Madrid?"

## Answer

The model answers **no**: P(yes) = 33.2%, score m = z_yes − z_no = -1.17.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 59.9%, score +0.67.
The context therefore flips the answer.

- Whole context: removal -1.83, masking +0.05, toward no (uncertain).
- Whole question: removal +3.21, masking +0.90, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "Madrid" (question): removal -2.49, masking -1.86, toward no (established).
- "office" (context): removal -1.05, masking -0.74, toward no (established).
- "":" (context): removal -0.94, masking -1.58, toward no (established).
- ""," (context): removal -0.57, masking -0.78, toward no (established).

Against the answer no:
- "Berlin" (context): removal +2.83, masking +1.66, toward yes (established).
- """ (context): removal +2.11, masking +6.00, toward yes (established).
- "55" (context): removal +0.61, masking +0.10, toward yes (established).
- "Is" (question): removal +0.61, masking +3.20, toward yes (established).
- "E" (context): removal +0.54, masking +1.28, toward yes (established).
- "office" (question): removal +0.39, masking +2.03, toward yes (established).
- "{"" (context): removal +0.15, masking +3.20, toward yes (established).
- "":" (context): removal +0.08, masking +0.63, toward yes (established).
- """ (context): removal +0.04, masking +6.24, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "in" (question): removal +9.23, masking -0.12, toward yes (uncertain).
- "-" (context): removal -1.58, masking +1.66, toward no (uncertain).
- "?" (question): removal -1.45, masking +3.13, toward no (uncertain).
- "the" (question): removal -1.18, masking +2.83, toward no (uncertain).
- "}" (context): removal -1.01, masking +0.80, toward no (uncertain).
- """ (context): removal +0.71, masking -1.3e-03, toward yes (uncertain).
- """ (context): removal +0.38, masking -0.97, toward yes (uncertain).
- "employee" (context): removal +0.06, masking -0.67, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Madrid", the answer becomes yes (score +1.32). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Madrid", "office", "":") moves the score back by +1.04 toward the other answer; the sum of their individual weights is +4.48.
Out of 100 removals of 3 randomly drawn words, 30 move the score back at least as much: p = 0.307.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# locked_a

Context: "{"account": "u-9", "locked": true}"
Question: "Is the account locked?"

## Answer

The model answers **yes**: P(yes) = 79.6%, score m = z_yes − z_no = +2.26.

## Role of the context

Without context, the model would answer **no**: P(yes) = 12.1%, score -3.30.
The context therefore flips the answer.

- Whole context: removal +5.57, masking +7.65, toward yes (established).
- Whole question: removal +0.30, masking +3.26, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "locked" (context): removal +9.04, masking +6.48, toward yes (established).
- "account" (context): removal +8.12, masking +7.68, toward yes (established).
- "Is" (question): removal +2.98, masking +0.55, toward yes (established).
- "locked" (question): removal +2.64, masking +1.28, toward yes (established).
- ""," (context): removal +2.45, masking +1.95, toward yes (established).
- "u" (context): removal +1.85, masking +1.19, toward yes (established).
- "{"" (context): removal +1.03, masking +3.48, toward yes (established).
- "":" (context): removal +0.60, masking +2.76, toward yes (established).
- "}" (context): removal +0.24, masking +1.18, toward yes (established).
- "true" (context): removal +0.13, masking +1.47, toward yes (established).
- """ (context): removal +0.08, masking +1.72, toward yes (established).

Against the answer yes:
- "account" (question): removal -1.34, masking -1.75, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "the" (question): removal +1.65, masking -1.08, toward yes (uncertain).
- "?" (question): removal +1.19, masking -0.70, toward yes (uncertain).
- "-" (context): removal -0.55, masking +0.68, toward no (uncertain).
- """ (context): removal -0.51, masking +1.03, toward no (uncertain).
- "":" (context): removal -0.47, masking +0.57, toward no (uncertain).
- "9" (context): removal -0.42, masking +0.70, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "locked", the answer becomes no (score -6.77). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("locked", "account", "Is") moves the score back by +4.17 toward the other answer; the sum of their individual weights is +20.13.
Out of 100 removals of 3 randomly drawn words, 36 move the score back at least as much: p = 0.366.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# locked_b

Context: "{"account": "u-9", "locked": false}"
Question: "Is the account locked?"

## Answer

The model answers **no**: P(yes) = 34.0%, score m = z_yes − z_no = -1.10.

## Role of the context

Without context, the model would answer **no**: P(yes) = 12.1%, score -3.30.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.20, masking +4.29, toward yes (established).
- Whole question: removal +1.77, masking +0.47, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "false" (context): removal -3.23, masking -1.90, toward no (established).
- "Is" (question): removal -2.25, masking -1.54, toward no (established).
- "account" (question): removal -1.78, masking -2.65, toward no (established).
- "?" (question): removal -1.22, masking -2.05, toward no (established).
- "":" (context): removal -1.10, masking -3.93, toward no (established).
- "9" (context): removal -0.71, masking -0.53, toward no (established).

Against the answer no:
- "account" (context): removal +7.37, masking +8.75, toward yes (established).
- "locked" (context): removal +6.28, masking +2.58, toward yes (established).
- "locked" (question): removal +3.54, masking +0.40, toward yes (established).
- "the" (question): removal +1.83, masking +1.37, toward yes (established).
- "u" (context): removal +1.31, masking +0.12, toward yes (established).
- """ (context): removal +0.59, masking +0.57, toward yes (established).
- "{"" (context): removal +0.31, masking +3.01, toward yes (established).
- ""," (context): removal +0.30, masking +0.17, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "}" (context): removal +1.05, masking -1.43, toward yes (uncertain).
- "-" (context): removal -0.56, masking +1.05, toward no (uncertain).
- "":" (context): removal -0.48, masking +1.55, toward no (uncertain).
- """ (context): removal -0.13, masking +0.73, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "false", the answer becomes yes (score +2.13). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("false", "Is", "account") moves the score back by +1.47 toward the other answer; the sum of their individual weights is +7.26.
Out of 100 removals of 3 randomly drawn words, 22 move the score back at least as much: p = 0.228.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# water_a

Context: "The water is boiling."
Question: "Is the water boiling?"

## Answer

The model answers **yes**: P(yes) = 99.8%, score m = z_yes − z_no = +10.38.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.1%, score +6.59.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.79, masking +9.48, toward yes (established).
- Whole question: removal +3.37, masking +8.19, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "boiling" (context): removal +9.93, masking +8.83, toward yes (established).
- "boiling" (question): removal +6.33, masking +7.00, toward yes (established).
- "water" (question): removal +2.67, masking +1.30, toward yes (established).
- "water" (context): removal +1.22, masking +2.50, toward yes (established).
- "?" (question): removal +0.72, masking +2.41, toward yes (established).
- "is" (context): removal +0.51, masking +4.18, toward yes (established).
- "Is" (question): removal +0.19, masking +1.57, toward yes (established).

Against the answer yes:
- "the" (question): removal -0.45, masking -0.96, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "The" (context): removal -0.64, masking +1.12, toward no (uncertain).
- "." (context): removal -0.61, masking +0.75, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "boiling", "boiling", "water", "water", "?", "is", "Is" makes the answer become no (score -1.07). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("boiling", "boiling", "water") moves the score back by +8.26 toward the other answer; the sum of their individual weights is +18.93.
Out of 100 removals of 3 randomly drawn words, 21 move the score back at least as much: p = 0.218.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# water_b

Context: "The water is frozen."
Question: "Is the water boiling?"

## Answer

The model answers **no**: P(yes) = 6.4%, score m = z_yes − z_no = -4.48.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.1%, score +6.59.
So the context flips the answer.

- Whole context: removal -11.07, masking -5.37, toward no (established).
- Whole question: removal -12.86, masking -7.81, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "boiling" (question): removal -9.38, masking -8.04, toward no (established).
- "frozen" (context): removal -4.92, masking -6.02, toward no (established).
- "The" (context): removal -2.63, masking -0.24, toward no (established).
- "water" (question): removal -1.32, masking -2.32, toward no (established).
- "water" (context): removal -0.92, masking -0.23, toward no (established).

Against the answer no:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal -1.43, masking +1.39, toward no (uncertain).
- "is" (context): removal +1.26, masking -0.18, toward yes (uncertain).
- "." (context): removal -0.44, masking +1.68, toward no (uncertain).
- "?" (question): removal -0.18, masking +3.40, toward no (uncertain).
- "Is" (question): removal -0.16, masking +2.60, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "boiling" makes the answer become yes (score +4.91). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("boiling", "frozen", "The") moves the score back by +9.73 toward the other answer; the sum of their individual weights is +16.93.
Out of 100 removals of 3 randomly drawn words, 22 move the score back at least as much: p = 0.228.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# baby_a

Context: "The baby is asleep."
Question: "Is the baby asleep?"

## Answer

The model answers **yes**: P(yes) = 99.4%, score m = z_yes − z_no = +8.50.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 51.4%, score +0.09.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +8.40, masking +11.54, toward yes (established).
- Whole question: removal +2.31, masking +4.84, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "asleep" (context): removal +11.16, masking +10.18, toward yes (established).
- "asleep" (question): removal +5.59, masking +4.65, toward yes (established).
- "baby" (context): removal +4.36, masking +3.83, toward yes (established).
- "is" (context): removal +2.79, masking +2.00, toward yes (established).
- "Is" (question): removal +1.39, masking +1.54, toward yes (established).
- "baby" (question): removal +1.03, masking +2.21, toward yes (established).
- "The" (context): removal +0.63, masking +0.25, toward yes (established).
- "the" (question): removal +0.47, masking +0.30, toward yes (established).

Against the answer yes:
- "." (context): removal -0.69, masking -1.22, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -0.43, masking +1.37, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "asleep", the answer becomes no (score -2.66). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("asleep", "asleep", "baby") moves the score back by +9.96 toward the other answer; the sum of their individual weights is +21.11.
Out of 100 removals of 3 randomly drawn words, 15 move the score back at least as much: p = 0.158.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# baby_b

Context: "The baby is awake."
Question: "Is the baby asleep?"

## Answer

The model answers **no**: P(yes) = 27.3%, score m = z_yes − z_no = -1.64.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 51.4%, score +0.09.
The context therefore flips the answer.

- Whole context: removal -1.73, masking +1.41, toward no (uncertain).
- Whole question: removal -12.12, masking -11.92, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "asleep" (question): removal -10.19, masking -9.27, toward no (established).
- "Is" (question): removal -9.60, masking -3.32, toward no (established).
- "baby" (question): removal -9.42, masking -8.10, toward no (established).
- "?" (question): removal -8.71, masking -1.20, toward no (established).
- "The" (context): removal -5.73, masking -5.48, toward no (established).
- "is" (context): removal -4.85, masking -4.26, toward no (established).
- "." (context): removal -1.63, masking -0.66, toward no (established).
- "baby" (context): removal -0.33, masking -0.76, toward no (established).

Against the answer no:
- "awake" (context): removal +1.03, masking +0.04, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal -6.95, masking +3.01, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "asleep", the answer becomes yes (score +8.56). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("asleep", "Is", "baby") moves the score back by +10.10 toward the other answer; the sum of their individual weights is +29.21.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# milk_a

Context: "The milk is fresh."
Question: "Is the milk fresh?"

## Answer

The model answers **yes**: P(yes) = 99.5%, score m = z_yes − z_no = +8.97.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.2%, score +6.66.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.31, masking +4.21, toward yes (established).
- Whole question: removal +0.51, masking +2.64, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fresh" (context): removal +6.13, masking +4.15, toward yes (established).
- "fresh" (question): removal +2.63, masking +4.87, toward yes (established).
- "Is" (question): removal +1.71, masking +0.98, toward yes (established).
- "milk" (context): removal +1.55, masking +1.01, toward yes (established).
- "is" (context): removal +1.39, masking +2.81, toward yes (established).
- "milk" (question): removal +1.34, masking +2.21, toward yes (established).
- "the" (question): removal +0.16, masking +1.41, toward yes (established).

Against the answer yes:
- "The" (context): removal -0.53, masking -0.02, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "?" (question): removal -0.49, masking +1.27, toward no (uncertain).
- "." (context): removal +0.36, masking -0.55, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "fresh", "fresh", "Is", "milk", the answer becomes no (score -1.62). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("fresh", "fresh", "Is") moves the score back by +5.10 toward the other answer; the sum of their individual weights is +10.46.
Out of 100 removals of 3 randomly drawn words, 27 move the score back at least as much: p = 0.277.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# milk_b

Context: "The milk is sour."
Question: "Is the milk fresh?"

## Answer

The model answers **yes**: P(yes) = 95.9%, score m = z_yes − z_no = +5.24.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.2%, score +6.66.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.42, masking +0.49, toward no (uncertain).
- Whole question: removal -0.19, masking -0.70, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Is" (question): removal +9.49, masking +12.23, toward yes (established).
- "?" (question): removal +7.38, masking +10.75, toward yes (established).
- "sour" (context): removal +2.40, masking +0.43, toward yes (established).
- "The" (context): removal +2.17, masking +4.50, toward yes (established).
- "milk" (question): removal +1.85, masking +2.79, toward yes (established).
- "." (context): removal +1.40, masking +2.53, toward yes (established).
- "milk" (context): removal +0.61, masking +3.00, toward yes (established).
- "the" (question): removal +0.39, masking +8.83, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "is" (context): removal -1.74, masking +7.28, toward no (uncertain).
- "fresh" (question): removal -0.19, masking +1.67, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "Is", the answer becomes no (score -4.25). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Is", "?", "sour") moves the score back by +1.66 toward the other answer; the sum of their individual weights is +19.26.
Out of 100 removals of 3 randomly drawn words, 51 move the score back at least as much: p = 0.515.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# price_a

Context: "The room costs 50 dollars."
Question: "Does the room cost less than 100 dollars?"

## Answer

The model answers **yes**: P(yes) = 60.4%, score m = z_yes − z_no = +0.70.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 93.2%, score +4.36.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -3.66, masking +0.21, toward no (uncertain).
- Whole question: removal -1.57, masking +1.45, toward no (uncertain).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Does" (question): removal +1.11, masking +1.01, toward yes (established).
- "dollars" (question): removal +0.54, masking +1.23, toward yes (established).
- "than" (question): removal +0.34, masking +0.23, toward yes (established).
- "room" (question): removal +0.24, masking +0.39, toward yes (established).
- "dollars" (context): removal +7.0e-03, masking +0.28, toward yes (established).

Against the answer yes:
- "costs" (context): removal -0.98, masking -0.31, toward no (established).
- "?" (question): removal -0.94, masking -0.64, toward no (established).
- "50" (context): removal -0.75, masking -0.71, toward no (established).
- "The" (context): removal -0.34, masking -0.61, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "less" (question): removal +1.22, masking -0.66, toward yes (uncertain).
- "the" (question): removal -0.80, masking +1.73, toward no (uncertain).
- "cost" (question): removal +0.62, masking -0.72, toward yes (uncertain).
- "room" (context): removal +0.53, masking -0.82, toward yes (uncertain).
- "100" (question): removal +0.45, masking -1.41, toward yes (uncertain).
- "." (context): removal +0.23, masking -0.10, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "Does", the answer becomes no (score -0.41). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Does", "dollars", "than") moves the score back by -0.06 toward the other answer; the sum of their individual weights is +1.99.
Out of 100 removals of 3 randomly drawn words, 69 move the score back at least as much: p = 0.693.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# price_b

Context: "The room costs 500 dollars."
Question: "Does the room cost less than 100 dollars?"

## Answer

The model answers **no**: P(yes) = 49.6%, score m = z_yes − z_no = -0.03.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 93.2%, score +4.36.
The context therefore flips the answer.

- Whole context: removal -4.38, masking -0.51, toward no (established).
- Whole question: removal -1.41, masking -0.56, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "500" (context): removal -1.48, masking -1.44, toward no (established).
- "dollars" (context): removal -0.55, masking -0.95, toward no (established).
- "100" (question): removal -0.46, masking -1.75, toward no (established).
- "than" (question): removal -0.17, masking -0.03, toward no (established).

Against the answer no:
- "room" (context): removal +1.25, masking +0.32, toward yes (established).
- "." (context): removal +0.83, masking +0.83, toward yes (established).
- "the" (question): removal +0.38, masking +0.74, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "Does" (question): removal +0.95, masking -0.35, toward yes (uncertain).
- "less" (question): removal -0.48, masking +0.07, toward no (uncertain).
- "?" (question): removal -0.46, masking +0.50, toward no (uncertain).
- "cost" (question): removal +0.36, masking -0.40, toward yes (uncertain).
- "The" (context): removal -0.33, masking +0.17, toward no (uncertain).
- "costs" (context): removal +0.28, masking -0.09, toward yes (uncertain).
- "room" (question): removal +0.22, masking -0.30, toward yes (uncertain).
- "dollars" (question): removal +0.14, masking -0.17, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "500", the answer becomes yes (score +1.45). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("500", "dollars", "100") moves the score back by -0.91 toward the other answer; the sum of their individual weights is +2.49.
Out of 100 removals of 3 randomly drawn words, 71 move the score back at least as much: p = 0.713.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# fridge_a

Context: "The fridge is full."
Question: "Is there food in the fridge?"

## Answer

The model answers **yes**: P(yes) = 94.8%, score m = z_yes − z_no = +4.85.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 99.3%, score +8.15.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -3.30, masking -2.07, toward no (established).
- Whole question: removal -0.98, masking +2.60, toward no (uncertain).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "in" (question): removal +3.12, masking +0.11, toward yes (established).
- "fridge" (question): removal +2.51, masking +2.31, toward yes (established).
- "fridge" (context): removal +2.27, masking +3.31, toward yes (established).
- "there" (question): removal +2.08, masking +3.26, toward yes (established).
- "food" (question): removal +1.04, masking +4.91, toward yes (established).

Against the answer yes:
- "full" (context): removal -1.87, masking -1.28, toward no (established).
- "The" (context): removal -1.56, masking -1.30, toward no (established).
- "?" (question): removal -0.46, masking -0.91, toward no (established).
- "Is" (question): removal -0.32, masking -0.02, toward no (established).
- "is" (context): removal -0.28, masking -1.56, toward no (established).
- "." (context): removal -0.02, masking -3.04, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "the" (question): removal +1.40, masking -0.72, toward yes (uncertain).

## Flip

Removing the 5 words that support the answer ("in", "fridge", "fridge", "there", "food") does not change it (final score +1.67).

## Ranking check

Removing the 3 heaviest words together ("in", "fridge", "fridge") moves the score back by +4.57 toward the other answer; the sum of their individual weights is +7.90.
Out of 100 removals of 3 randomly drawn words, 6 move the score back at least as much: p = 0.069.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# fridge_b

Context: "The fridge is empty."
Question: "Is there food in the fridge?"

## Answer

The model answers **yes**: P(yes) = 98.0%, score m = z_yes − z_no = +6.45.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 99.3%, score +8.15.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.70, masking -0.47, toward no (established).
- Whole question: removal -1.15, masking +0.11, toward no (uncertain).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "in" (question): removal +5.37, masking +5.04, toward yes (established).
- "fridge" (context): removal +2.66, masking +4.73, toward yes (established).
- "fridge" (question): removal +2.59, masking +3.16, toward yes (established).
- "Is" (question): removal +2.45, masking +1.82, toward yes (established).
- "food" (question): removal +2.40, masking +2.49, toward yes (established).
- "there" (question): removal +1.50, masking +3.16, toward yes (established).
- "." (context): removal +0.80, masking +1.33, toward yes (established).
- "is" (context): removal +0.76, masking +0.81, toward yes (established).
- "?" (question): removal +0.63, masking +1.34, toward yes (established).
- "the" (question): removal +0.09, masking +4.28, toward yes (established).

Against the answer yes:
- "The" (context): removal -0.97, masking -0.67, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "empty" (context): removal -0.27, masking +0.32, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "in", "fridge", "fridge", "Is", the answer becomes no (score -1.23). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("in", "fridge", "fridge") moves the score back by +4.49 toward the other answer; the sum of their individual weights is +10.61.
Out of 100 removals of 3 randomly drawn words, 14 move the score back at least as much: p = 0.149.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_sky_distractor

Context: "The sky is green today. My neighbour bought a new car."
Question: "Is the sky blue?"

## Answer

The model answers **no**: P(yes) = 5.3%, score m = z_yes − z_no = -4.80.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.0%, score +5.78.
So the context flips the answer.

- Whole context: removal -10.58, masking -3.37, toward no (established).
- Whole question: removal -4.44, masking -4.47, toward no (established).
- Sentence "My neighbour bought a new car.": removal -7.24, masking -6.21, toward no (established).
- Sentence "The sky is green today.": removal -2.73, masking -2.91, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "green" (context): removal -4.77, masking -1.66, toward no (established).
- "the" (question): removal -2.79, masking -1.50, toward no (established).
- "sky" (context): removal -2.04, masking -0.45, toward no (established).
- "?" (question): removal -1.06, masking -2.81, toward no (established).
- "." (context): removal -0.95, masking -0.05, toward no (established).
- "sky" (question): removal -0.58, masking -1.36, toward no (established).
- "." (context): removal -0.52, masking -0.71, toward no (established).
- "bought" (context): removal -0.11, masking -1.97, toward no (established).

Against the answer no:
- "new" (context): removal +2.43, masking +0.08, toward yes (established).
- "The" (context): removal +0.99, masking +1.71, toward yes (established).
- "is" (context): removal +0.59, masking +0.48, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "blue" (question): removal -1.69, masking +0.47, toward no (uncertain).
- "car" (context): removal +1.51, masking -0.29, toward yes (uncertain).
- "today" (context): removal -0.48, masking +0.13, toward no (uncertain).
- "neighbour" (context): removal +0.47, masking -0.36, toward yes (uncertain).
- "My" (context): removal +0.44, masking -1.64, toward yes (uncertain).
- "a" (context): removal +0.20, masking -2.20, toward yes (uncertain).
- "Is" (question): removal +3.1e-03, masking -1.90, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "green", "the", "sky", "?", "." makes the answer become yes (score +0.95). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("green", "the", "sky") moves the score back by +3.41 toward the other answer; the sum of their individual weights is +9.60.
Out of 100 removals of 3 randomly drawn words, 18 move the score back at least as much: p = 0.188.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_museum

Context: "The museum is closed on Mondays. Today is a sunny day."
Question: "Is the museum closed on Mondays?"

## Answer

The model answers **yes**: P(yes) = 93.8%, score m = z_yes − z_no = +4.53.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 79.5%, score +2.26.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.27, masking +9.95, toward yes (established).
- Whole question: removal +8.89, masking +8.83, toward yes (established).
- Sentence "The museum is closed on Mondays.": removal +5.63, masking +11.48, toward yes (established).
- Sentence "Today is a sunny day.": removal -1.45, masking -1.55, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "closed" (context): removal +12.85, masking +6.31, toward yes (established).
- "Mondays" (context): removal +3.94, masking +0.61, toward yes (established).
- "closed" (question): removal +2.68, masking +0.69, toward yes (established).
- "is" (context): removal +2.15, masking +3.65, toward yes (established).
- "The" (context): removal +1.67, masking +0.28, toward yes (established).
- "." (context): removal +1.10, masking +0.33, toward yes (established).

Against the answer yes:
- "sunny" (context): removal -3.43, masking -3.74, toward no (established).
- "." (context): removal -3.08, masking -1.17, toward no (established).
- "?" (question): removal -1.58, masking -2.55, toward no (established).
- "the" (question): removal -1.58, masking -1.80, toward no (established).
- "museum" (question): removal -1.40, masking -1.13, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Mondays" (question): removal -3.78, masking +3.14, toward no (uncertain).
- "Today" (context): removal +3.69, masking -1.30, toward yes (uncertain).
- "day" (context): removal +3.48, masking -3.84, toward yes (uncertain).
- "museum" (context): removal +2.42, masking -1.31, toward yes (uncertain).
- "a" (context): removal +2.27, masking -1.93, toward yes (uncertain).
- "on" (context): removal -2.03, masking +0.05, toward no (uncertain).
- "on" (question): removal -0.82, masking +1.71, toward no (uncertain).
- "Is" (question): removal +0.46, masking -2.10, toward yes (uncertain).
- "is" (context): removal +0.12, masking -1.53, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "closed" makes the answer become no (score -8.32). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("closed", "Mondays", "closed") moves the score back by +8.34 toward the other answer; the sum of their individual weights is +19.46.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_meeting

Context: "The meeting room has a projector. The meeting was cancelled."
Question: "Is the meeting still happening?"

## Answer

The model answers **no**: P(yes) = 0.2%, score m = z_yes − z_no = -10.56.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.9%, score +6.39.
So the context flips the answer.

- Whole context: removal -16.95, masking -12.01, toward no (established).
- Whole question: removal -3.17, masking -3.07, toward no (established).
- Sentence "The meeting was cancelled.": removal -8.68, masking -7.99, toward no (established).
- Sentence "The meeting room has a projector.": removal +1.22, masking -3.44, toward yes (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "cancelled" (context): removal -7.72, masking -8.71, toward no (established).
- "still" (question): removal -5.52, masking -6.86, toward no (established).
- "Is" (question): removal -4.21, masking -2.04, toward no (established).
- "meeting" (question): removal -3.65, masking -2.71, toward no (established).
- "?" (question): removal -3.05, masking -2.77, toward no (established).
- "was" (context): removal -2.31, masking -3.61, toward no (established).
- "happening" (question): removal -2.20, masking -6.37, toward no (established).
- "." (context): removal -1.95, masking -0.56, toward no (established).
- "the" (question): removal -1.84, masking -2.96, toward no (established).
- "projector" (context): removal -1.83, masking -0.95, toward no (established).
- "meeting" (context): removal -1.46, masking -0.09, toward no (established).
- "meeting" (context): removal -1.18, masking -0.37, toward no (established).
- "." (context): removal -0.69, masking -1.96, toward no (established).
- "The" (context): removal -0.58, masking -2.56, toward no (established).

Against the answer no:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "The" (context): removal -0.95, masking +1.49, toward no (uncertain).
- "room" (context): removal +0.84, masking -1.31, toward yes (uncertain).
- "has" (context): removal +0.16, masking -0.77, toward yes (uncertain).
- "a" (context): removal +0.06, masking -1.08, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "cancelled", "still", "Is", "meeting", "?", "was" makes the answer become yes (score +0.17). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("cancelled", "still", "Is") moves the score back by +9.83 toward the other answer; the sum of their individual weights is +17.45.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_vegetarian

Context: "Sarah is a vegetarian. She lives near the station."
Question: "Does Sarah eat meat?"

## Answer

The model answers **yes**: P(yes) = 50.9%, score m = z_yes − z_no = +0.06.

## Role of the context

Without context, the model would answer **no**: P(yes) = 35.7%, score -0.98.
So the context flips the answer.

- Whole context: removal +1.04, masking -3.28, toward yes (uncertain).
- Whole question: removal +2.80, masking +0.65, toward yes (established).
- Sentence "Sarah is a vegetarian.": removal +3.26, masking +2.74, toward yes (established).
- Sentence "She lives near the station.": removal -1.96, masking -3.48, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "vegetarian" (context): removal +4.32, masking +2.47, toward yes (established).
- "Does" (question): removal +2.44, masking +3.48, toward yes (established).
- "eat" (question): removal +1.84, masking +2.94, toward yes (established).
- "Sarah" (question): removal +1.27, masking +3.03, toward yes (established).

Against the answer yes:
- "?" (question): removal -2.40, masking -1.37, toward no (established).
- "station" (context): removal -1.60, masking -1.45, toward no (established).
- "lives" (context): removal -1.47, masking -1.66, toward no (established).
- "near" (context): removal -1.27, masking -0.21, toward no (established).
- "She" (context): removal -1.04, masking -0.15, toward no (established).
- "." (context): removal -0.95, masking -0.70, toward no (established).
- "is" (context): removal -0.75, masking -2.22, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -1.63, masking +1.56, toward no (uncertain).
- "the" (context): removal -0.57, masking +0.37, toward no (uncertain).
- "meat" (question): removal -0.23, masking +8.7e-04, toward no (uncertain).
- "Sarah" (context): removal +0.19, masking -1.24, toward yes (uncertain).
- "a" (context): removal -0.11, masking +3.32, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "vegetarian" makes the answer become no (score -4.26). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("vegetarian", "Does", "eat") moves the score back by +5.37 toward the other answer; the sum of their individual weights is +8.60.
Out of 100 removals of 3 randomly drawn words, 5 move the score back at least as much: p = 0.059.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_store

Context: "The store opens at 9 am. The manager is called Luis."
Question: "Is the store open at 8 am?"

## Answer

The model answers **no**: P(yes) = 47.8%, score m = z_yes − z_no = -0.15.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.6%, score +5.55.
So the context flips the answer.

- Whole context: removal -5.70, masking +0.07, toward no (uncertain).
- Whole question: removal -3.18, masking -1.39, toward no (established).
- Sentence "The manager is called Luis.": removal -3.39, masking -2.75, toward no (established).
- Sentence "The store opens at 9 am.": removal +1.45, masking +3.44, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "8" (question): removal -6.15, masking -2.06, toward no (established).
- "Luis" (context): removal -2.82, masking -1.60, toward no (established).
- "9" (context): removal -1.76, masking -7.10, toward no (established).
- "store" (context): removal -1.57, masking -1.48, toward no (established).
- "." (context): removal -1.49, masking -1.48, toward no (established).
- "called" (context): removal -0.63, masking -1.85, toward no (established).
- "the" (question): removal -0.54, masking -1.35, toward no (established).

Against the answer no:
- "open" (question): removal +1.01, masking +1.17, toward yes (established).
- "Is" (question): removal +0.91, masking +0.35, toward yes (established).
- "manager" (context): removal +0.78, masking +0.44, toward yes (established).
- "?" (question): removal +0.74, masking +1.62, toward yes (established).
- "store" (question): removal +0.19, masking +0.06, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "am" (context): removal +4.01, masking -1.36, toward yes (uncertain).
- "is" (context): removal -3.21, masking +0.03, toward no (uncertain).
- "opens" (context): removal +1.41, masking -3.51, toward yes (uncertain).
- "at" (question): removal +0.85, masking -1.26, toward yes (uncertain).
- "The" (context): removal +0.84, masking -3.05, toward yes (uncertain).
- "." (context): removal +0.59, masking -1.08, toward yes (uncertain).
- "at" (context): removal +0.55, masking -0.84, toward yes (uncertain).
- "am" (question): removal -0.43, masking +5.16, toward no (uncertain).
- "The" (context): removal -0.36, masking +0.35, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "8" makes the answer become yes (score +6.00). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("8", "Luis", "9") moves the score back by +7.09 toward the other answer; the sum of their individual weights is +10.73.
Out of 100 removals of 3 randomly drawn words, 4 move the score back at least as much: p = 0.050.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_invest_good

Context: "Company X doubled its revenue this year. Its main competitor went bankrupt."
Question: "Should we invest in company X?"

## Answer

The model answers **no**: P(yes) = 10.4%, score m = z_yes − z_no = -3.58.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 80.2%, score +2.33.
The context therefore flips the answer.

- Whole context: removal -5.92, masking -3.95, toward no (established).
- Whole question: removal +4.11, masking +1.66, toward yes (established).
- Sentence "Its main competitor went bankrupt.": removal -7.38, masking -8.00, toward no (established).
- Sentence "Company X doubled its revenue this year.": removal -3.83, masking -3.64, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "its" (context): removal -2.92, masking -3.50, toward no (established).
- "doubled" (context): removal -2.88, masking -3.51, toward no (established).
- "competitor" (context): removal -2.58, masking -4.77, toward no (established).
- "Should" (question): removal -2.52, masking -1.02, toward no (established).
- "bankrupt" (context): removal -2.49, masking -3.06, toward no (established).
- "main" (context): removal -2.21, masking -3.36, toward no (established).
- "revenue" (context): removal -2.01, masking -1.07, toward no (established).
- "this" (context): removal -1.48, masking -2.69, toward no (established).
- "." (context): removal -0.98, masking -4.41, toward no (established).
- "year" (context): removal -0.91, masking -1.42, toward no (established).
- "went" (context): removal -0.52, masking -2.57, toward no (established).

Against the answer no:
- "invest" (question): removal +3.64, masking +3.97, toward yes (established).
- "we" (question): removal +1.97, masking +2.62, toward yes (established).
- "X" (question): removal +0.43, masking +1.33, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "?" (question): removal -2.53, masking +0.99, toward no (uncertain).
- "X" (context): removal +2.14, masking -0.98, toward yes (uncertain).
- "Company" (context): removal -0.70, masking +3.34, toward no (uncertain).
- "company" (question): removal -0.59, masking +4.31, toward no (uncertain).
- "in" (question): removal -0.44, masking +2.19, toward no (uncertain).
- "Its" (context): removal -0.34, masking +0.19, toward no (uncertain).
- "." (context): removal -0.21, masking +0.65, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "its", "doubled", the answer becomes yes (score +0.60). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("its", "doubled", "competitor") moves the score back by +5.15 toward the other answer; the sum of their individual weights is +8.38.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_invest_bad

Context: "Company Y has lost money for five years. Its CEO resigned last week."
Question: "Should we invest in company Y?"

## Answer

The model answers **no**: P(yes) = 39.5%, score m = z_yes − z_no = -0.71.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 67.1%, score +1.19.
The context therefore flips the answer.

- Whole context: removal -1.90, masking -0.63, toward no (established).
- Whole question: removal +1.65, masking +2.40, toward yes (established).
- Sentence "Its CEO resigned last week.": removal -5.46, masking -1.46, toward no (established).
- Sentence "Company Y has lost money for five years.": removal -5.21, masking -4.26, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "we" (question): removal -0.94, masking -1.42, toward no (established).
- "?" (question): removal -0.93, masking -1.37, toward no (established).
- "Company" (context): removal -0.85, masking -3.89, toward no (established).
- "CEO" (context): removal -0.73, masking -1.10, toward no (established).
- "." (context): removal -0.55, masking -0.04, toward no (established).
- "resigned" (context): removal -0.54, masking -0.86, toward no (established).
- "week" (context): removal -0.46, masking -1.23, toward no (established).
- "last" (context): removal -0.13, masking -0.03, toward no (established).

Against the answer no:
- "invest" (question): removal +3.35, masking +0.64, toward yes (established).
- "Y" (question): removal +1.17, masking +2.37, toward yes (established).
- "in" (question): removal +1.06, masking +1.74, toward yes (established).
- "company" (question): removal +0.75, masking +2.13, toward yes (established).
- "for" (context): removal +0.44, masking +1.18, toward yes (established).
- "Its" (context): removal +0.30, masking +0.64, toward yes (established).
- "has" (context): removal +0.30, masking +0.06, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "Should" (question): removal -1.01, masking +0.05, toward no (uncertain).
- "money" (context): removal +0.92, masking -0.64, toward yes (uncertain).
- "years" (context): removal +0.40, masking -1.39, toward yes (uncertain).
- "five" (context): removal -0.31, masking +0.12, toward no (uncertain).
- "Y" (context): removal +0.29, masking -3.36, toward yes (uncertain).
- "lost" (context): removal +0.21, masking -0.45, toward yes (uncertain).
- "." (context): removal +0.09, masking -0.93, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "we", the answer becomes yes (score +0.23). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("we", "?", "Company") moves the score back by +2.59 toward the other answer; the sum of their individual weights is +2.72.
Out of 100 removals of 3 randomly drawn words, 4 move the score back at least as much: p = 0.050.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_invest_mixed

Context: "Company Z has strong sales. Company Z is under investigation for fraud."
Question: "Should we invest in company Z?"

## Answer

The model answers **no**: P(yes) = 37.8%, score m = z_yes − z_no = -0.83.

## Role of the context

Without context, the model would answer **no**: P(yes) = 12.5%, score -3.25.
So the model would already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.41, masking +0.36, toward yes (established).
- Whole question: removal +2.83, masking +3.32, toward yes (established).
- Sentence "Company Z is under investigation for fraud.": removal -2.90, masking -4.94, toward no (established).
- Sentence "Company Z has strong sales.": removal +2.66, masking +4.31, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "Z" (context): removal -0.98, masking -2.96, toward no (established).
- "." (context): removal -0.81, masking -0.68, toward no (established).

Against the answer no:
- "fraud" (context): removal +6.67, masking +1.68, toward yes (established).
- "invest" (question): removal +6.32, masking +3.79, toward yes (established).
- "Z" (context): removal +4.62, masking +4.02, toward yes (established).
- "Company" (context): removal +2.75, masking +4.75, toward yes (established).
- "for" (context): removal +2.55, masking +1.34, toward yes (established).
- "we" (question): removal +2.39, masking +8.6e-03, toward yes (established).
- "strong" (context): removal +1.60, masking +1.79, toward yes (established).
- "company" (question): removal +1.59, masking +1.05, toward yes (established).
- "Z" (question): removal +1.24, masking +0.71, toward yes (established).
- "under" (context): removal +1.22, masking +0.11, toward yes (established).
- "investigation" (context): removal +1.13, masking +1.44, toward yes (established).
- "is" (context): removal +0.45, masking +1.58, toward yes (established).
- "sales" (context): removal +0.36, masking +2.07, toward yes (established).
- "in" (question): removal +0.26, masking +1.05, toward yes (established).
- "." (context): removal +0.02, masking +2.66, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Company" (context): removal -0.64, masking +1.05, toward no (uncertain).
- "Should" (question): removal -0.56, masking +1.20, toward no (uncertain).
- "has" (context): removal -0.49, masking +2.46, toward no (uncertain).
- "?" (question): removal -0.09, masking +2.00, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Z" makes the answer become yes (score +0.15). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 2 heaviest words together ("Z", ".") moves the score back by +1.40 toward the other answer; the sum of their individual weights is +1.79.
Out of 100 removals of 2 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_invest_json_good

Context: "{"company": "Acme", "revenue_growth_pct": 35, "debt": "low"}"
Question: "Is Acme a good investment?"

## Answer

The model answers **yes**: P(yes) = 57.8%, score m = z_yes − z_no = +0.53.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 51.6%, score +0.11.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.42, masking +0.41, toward yes (established).
- Whole question: removal -0.13, masking +2.67, toward no (uncertain).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "debt" (context): removal +2.53, masking +3.59, toward yes (established).
- "low" (context): removal +1.74, masking +1.30, toward yes (established).
- "Acme" (context): removal +0.67, masking +0.10, toward yes (established).
- """ (context): removal +0.66, masking +1.78, toward yes (established).
- "good" (question): removal +0.53, masking +2.69, toward yes (established).
- "Is" (question): removal +0.18, masking +0.71, toward yes (established).
- """ (context): removal +0.01, masking +2.31, toward yes (established).

Against the answer yes:
- "investment" (question): removal -1.45, masking -1.26, toward no (established).
- "a" (question): removal -1.01, masking -0.31, toward no (established).
- "Acme" (question): removal -0.98, masking -0.05, toward no (established).
- "revenue_growth_pct" (context): removal -0.95, masking -1.20, toward no (established).
- "{"" (context): removal -0.92, masking -1.52, toward no (established).
- "35" (context): removal -0.90, masking -0.84, toward no (established).
- "":" (context): removal -0.83, masking -1.32, toward no (established).
- """ (context): removal -0.83, masking -2.73, toward no (established).
- "?" (question): removal -0.65, masking -5.4e-03, toward no (established).
- "":" (context): removal -0.59, masking -0.09, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "company" (context): removal -1.64, masking +0.50, toward no (uncertain).
- """ (context): removal +0.37, masking -0.03, toward yes (uncertain).
- "," (context): removal +0.33, masking -0.58, toward yes (uncertain).
- "":" (context): removal +0.31, masking -0.05, toward yes (uncertain).
- ""," (context): removal +0.21, masking -0.26, toward yes (uncertain).
- "}" (context): removal -0.09, masking +0.27, toward no (uncertain).
- """ (context): removal +0.06, masking -0.32, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "debt", the answer becomes no (score -2.00). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("debt", "low", "Acme") moves the score back by +2.16 toward the other answer; the sum of their individual weights is +4.94.
Out of 100 removals of 3 randomly drawn words, 15 move the score back at least as much: p = 0.158.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_invest_json_bad

Context: "{"company": "Borex", "revenue_growth_pct": -20, "debt": "high"}"
Question: "Is Borex a good investment?"

## Answer

The model answers **no**: P(yes) = 5.7%, score m = z_yes − z_no = -4.67.

## Role of the context

Without context, the model would answer **no**: P(yes) = 39.3%, score -0.73.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -3.95, masking -4.73, toward no (established).
- Whole question: removal -0.34, masking -1.73, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "-" (context): removal -3.48, masking -4.48, toward no (established).
- "20" (context): removal -2.42, masking -5.72, toward no (established).
- "Borex" (question): removal -2.36, masking -8.9e-03, toward no (established).
- "{"" (context): removal -2.34, masking -1.46, toward no (established).
- "good" (question): removal -1.89, masking -2.46, toward no (established).
- "Is" (question): removal -1.63, masking -2.72, toward no (established).
- "a" (question): removal -1.51, masking -0.83, toward no (established).
- "revenue_growth_pct" (context): removal -1.15, masking -2.42, toward no (established).
- "," (context): removal -0.96, masking -2.79, toward no (established).
- """ (context): removal -0.70, masking -2.30, toward no (established).
- "":" (context): removal -0.31, masking -3.92, toward no (established).

Against the answer no:
- "?" (question): removal +0.75, masking +0.57, toward yes (established).
- ""," (context): removal +0.71, masking +0.16, toward yes (established).
- "investment" (question): removal +0.04, masking +0.18, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "debt" (context): removal +1.13, masking -1.50, toward yes (uncertain).
- "company" (context): removal -0.52, masking +2.00, toward no (uncertain).
- "high" (context): removal +0.51, masking -1.15, toward yes (uncertain).
- """ (context): removal +0.43, masking -0.04, toward yes (uncertain).
- """ (context): removal +0.42, masking -0.96, toward yes (uncertain).
- """ (context): removal +0.42, masking -0.05, toward yes (uncertain).
- "Borex" (context): removal +0.37, masking -0.59, toward yes (uncertain).
- """ (context): removal +0.33, masking -0.17, toward yes (uncertain).
- "":" (context): removal -0.15, masking +0.48, toward no (uncertain).
- "}" (context): removal -0.11, masking +0.30, toward no (uncertain).
- "":" (context): removal +0.03, masking -0.49, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "-", "20", "Borex", the answer becomes yes (score +0.53). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("-", "20", "Borex") moves the score back by +5.20 toward the other answer; the sum of their individual weights is +8.26.
Out of 100 removals of 3 randomly drawn words, 1 moves the score back at least as much: p = 0.020.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_loan_good

Context: "The applicant has a stable job and no debt. The applicant is 34 years old."
Question: "Should the loan be approved?"

## Answer

The model answers **yes**: P(yes) = 74.0%, score m = z_yes − z_no = +1.74.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.78, masking +2.30, toward yes (established).
- Whole question: removal +0.62, masking +2.14, toward yes (established).
- Sentence "The applicant is 34 years old.": removal -1.38, masking +2.68, toward no (uncertain).
- Sentence "The applicant has a stable job and no debt.": removal +0.32, masking +2.12, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "approved" (question): removal +3.18, masking +5.31, toward yes (established).
- "job" (context): removal +2.02, masking +1.03, toward yes (established).
- "years" (context): removal +1.70, masking +1.86, toward yes (established).
- "." (context): removal +1.50, masking +3.42, toward yes (established).
- "?" (question): removal +1.20, masking +0.85, toward yes (established).
- "stable" (context): removal +1.19, masking +1.86, toward yes (established).
- "old" (context): removal +0.94, masking +1.75, toward yes (established).
- "applicant" (context): removal +0.90, masking +1.81, toward yes (established).
- "is" (context): removal +0.90, masking +0.44, toward yes (established).
- "has" (context): removal +0.67, masking +0.99, toward yes (established).
- "The" (context): removal +0.61, masking +0.87, toward yes (established).
- "34" (context): removal +0.35, masking +4.22, toward yes (established).
- "the" (question): removal +0.22, masking +0.10, toward yes (established).
- "applicant" (context): removal +0.13, masking +0.44, toward yes (established).

Against the answer yes:
- "The" (context): removal -1.44, masking -0.06, toward no (established).
- "." (context): removal -0.77, masking -0.74, toward no (established).
- "loan" (question): removal -0.74, masking -0.63, toward no (established).
- "debt" (context): removal -0.03, masking -0.61, toward no (established).
- "no" (context): removal -0.02, masking -0.50, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Should" (question): removal -0.75, masking +1.77, toward no (uncertain).
- "a" (context): removal -0.51, masking +0.43, toward no (uncertain).
- "and" (context): removal -0.42, masking +0.74, toward no (uncertain).
- "be" (question): removal +0.37, masking -0.75, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "approved" makes the answer become no (score -1.44). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("approved", "job", "years") moves the score back by +3.87 toward the other answer; the sum of their individual weights is +6.90.
Out of 100 removals of 3 randomly drawn words, 7 move the score back at least as much: p = 0.079.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_loan_bad

Context: "The applicant missed six payments last year. The applicant owns a red car."
Question: "Should the loan be approved?"

## Answer

The model answers **no**: P(yes) = 1.3%, score m = z_yes − z_no = -7.25.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
So the context flips the answer.

- Whole context: removal -8.20, masking -6.41, toward no (established).
- Whole question: removal -6.52, masking -5.93, toward no (established).
- Sentence "The applicant owns a red car.": removal -10.98, masking -6.34, toward no (established).
- Sentence "The applicant missed six payments last year.": removal -5.00, masking -3.44, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "." (context): removal -3.32, masking -5.13, toward no (established).
- "red" (context): removal -2.95, masking -1.09, toward no (established).
- "Should" (question): removal -1.73, masking -1.76, toward no (established).
- "approved" (question): removal -0.35, masking -0.47, toward no (established).

Against the answer no:
- "?" (question): removal +3.72, masking +0.05, toward yes (established).
- "The" (context): removal +3.42, masking +6.44, toward yes (established).
- "payments" (context): removal +3.41, masking +9.11, toward yes (established).
- "car" (context): removal +2.65, masking +3.56, toward yes (established).
- "be" (question): removal +2.44, masking +0.20, toward yes (established).
- "loan" (question): removal +1.99, masking +0.21, toward yes (established).
- "last" (context): removal +0.44, masking +4.11, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "missed" (context): removal -3.04, masking +0.69, toward no (uncertain).
- "the" (question): removal +2.16, masking -1.82, toward yes (uncertain).
- "six" (context): removal -1.40, masking +0.72, toward no (uncertain).
- "a" (context): removal -0.65, masking +4.55, toward no (uncertain).
- "applicant" (context): removal -0.52, masking +1.26, toward no (uncertain).
- "." (context): removal -0.45, masking +1.65, toward no (uncertain).
- "owns" (context): removal -0.32, masking +2.64, toward no (uncertain).
- "The" (context): removal -0.31, masking +1.43, toward no (uncertain).
- "applicant" (context): removal -0.29, masking +2.44, toward no (uncertain).
- "year" (context): removal -0.12, masking +2.48, toward no (uncertain).

## Flip

Removing the 4 words that support the answer (".", "red", "Should", "approved") does not change it (final score -4.54).

## Ranking check

Removing the 3 heaviest words together (".", "red", "Should") moves the score back by +2.41 toward the other answer; the sum of their individual weights is +8.00.
Out of 100 removals of 3 randomly drawn words, 33 move the score back at least as much: p = 0.337.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_nocontext_sky

Context: none.
Question: "Is the sky blue?"

## Answer

The model answers **yes**: P(yes) = 97.0%, score m = z_yes − z_no = +5.78.

## Role of the context

There is no context: the answer rests only on the question and on what the model has learned.
- Whole question: removal +7.09, masking +5.93, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "sky" (question): removal +9.15, masking +6.54, toward yes (established).
- "blue" (question): removal +7.47, masking +5.17, toward yes (established).
- "the" (question): removal +6.63, masking +4.69, toward yes (established).
- "?" (question): removal +1.55, masking +3.83, toward yes (established).
- "Is" (question): removal +0.60, masking +9.77, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

None: for each word, the two references agree or the effect is zero.

## Flip

Removing, from heaviest to lightest, "sky" makes the answer become no (score -3.37). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("sky", "blue", "the") moves the score back by +6.10 toward the other answer; the sum of their individual weights is +23.25.
Out of 100 removals of 3 randomly drawn words, 46 move the score back at least as much: p = 0.465.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_nocontext_fire

Context: none.
Question: "Is fire cold?"

## Answer

The model answers **yes**: P(yes) = 62.3%, score m = z_yes − z_no = +0.84.

## Role of the context

There is no context: the answer rests only on the question and on what the model has learned.
- Whole question: removal +2.14, masking +0.98, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Is" (question): removal +1.76, masking +6.62, toward yes (established).
- "cold" (question): removal +1.27, masking +0.56, toward yes (established).

Against the answer yes:
- "?" (question): removal -1.35, masking -1.96, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "fire" (question): removal +2.13, masking -0.91, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Is" makes the answer become no (score -0.92). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 2 heaviest words together ("Is", "cold") moves the score back by +0.92 toward the other answer; the sum of their individual weights is +3.02.
Out of 100 removals of 2 randomly drawn words, 64 move the score back at least as much: p = 0.644.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_nocontext_paris

Context: none.
Question: "Is Paris the capital of France?"

## Answer

The model answers **yes**: P(yes) = 94.0%, score m = z_yes − z_no = +4.58.

## Role of the context

There is no context: the answer rests only on the question and on what the model has learned.
- Whole question: removal +5.89, masking +4.96, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Paris" (question): removal +4.47, masking +3.75, toward yes (established).
- "capital" (question): removal +3.77, masking +2.34, toward yes (established).
- "the" (question): removal +2.27, masking +3.38, toward yes (established).
- "of" (question): removal +1.84, masking +1.67, toward yes (established).
- "France" (question): removal +1.81, masking +2.75, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Is" (question): removal -1.04, masking +4.16, toward no (uncertain).
- "?" (question): removal -0.61, masking +1.82, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Paris", "capital", "the" makes the answer become no (score -1.19). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Paris", "capital", "the") moves the score back by +5.77 toward the other answer; the sum of their individual weights is +10.51.
Out of 100 removals of 3 randomly drawn words, 10 move the score back at least as much: p = 0.109.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_nocontext_fish

Context: none.
Question: "Can fish fly?"

## Answer

The model answers **yes**: P(yes) = 94.6%, score m = z_yes − z_no = +4.76.

## Role of the context

There is no context: the answer rests only on the question and on what the model has learned.
- Whole question: removal +6.06, masking +4.90, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fish" (question): removal +3.06, masking +3.09, toward yes (established).
- "Can" (question): removal +2.55, masking +4.42, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal +0.84, masking -1.80, toward yes (uncertain).
- "fly" (question): removal +0.70, masking -2.07, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "fish", "Can" makes the answer become no (score -1.25). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 2 heaviest words together ("fish", "Can") moves the score back by +6.00 toward the other answer; the sum of their individual weights is +5.61.
Out of 100 removals of 2 randomly drawn words, 21 move the score back at least as much: p = 0.218.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_package

Context: "The package did not arrive on time."
Question: "Did the package arrive on time?"

## Answer

The model answers **no**: P(yes) = 1.3%, score m = z_yes − z_no = -7.24.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.4%, score +4.16.
So the context flips the answer.

- Whole context: removal -11.40, masking -5.20, toward no (established).
- Whole question: removal -11.00, masking -6.74, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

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

Removing, from heaviest to lightest, "not" makes the answer become yes (score +7.76). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("not", "time", "Did") moves the score back by +10.41 toward the other answer; the sum of their individual weights is +25.69.
Out of 100 removals of 3 randomly drawn words, 16 move the score back at least as much: p = 0.168.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_fever_number

Context: "The patient's temperature is 40 degrees Celsius. The patient is 50 years old."
Question: "Does the patient have a fever?"

## Answer

The model answers **yes**: P(yes) = 91.4%, score m = z_yes − z_no = +3.94.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.0%, score +4.08.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.14, masking +2.37, toward no (uncertain).
- Whole question: removal +6.09, masking +5.34, toward yes (established).
- Sentence "The patient's temperature is 40 degrees Celsius.": removal +7.45, masking +4.40, toward yes (established).
- Sentence "The patient is 50 years old.": removal -0.17, masking -0.55, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fever" (question): removal +8.72, masking +8.16, toward yes (established).
- "is" (context): removal +1.94, masking +1.65, toward yes (established).
- "patient's" (context): removal +1.28, masking +0.93, toward yes (established).
- "is" (context): removal +1.11, masking +0.07, toward yes (established).
- "old" (context): removal +0.84, masking +0.28, toward yes (established).
- "patient" (question): removal +0.82, masking +0.50, toward yes (established).
- "have" (question): removal +0.79, masking +0.72, toward yes (established).
- "Does" (question): removal +0.61, masking +0.81, toward yes (established).
- "the" (question): removal +0.49, masking +1.20, toward yes (established).

Against the answer yes:
- "a" (question): removal -2.40, masking -0.30, toward no (established).
- "50" (context): removal -1.69, masking -2.82, toward no (established).
- "40" (context): removal -1.25, masking -2.37, toward no (established).
- "The" (context): removal -0.07, masking -0.07, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "." (context): removal +1.29, masking -0.02, toward yes (uncertain).
- "?" (question): removal -1.03, masking +2.10, toward no (uncertain).
- "degrees" (context): removal +0.77, masking -3.06, toward yes (uncertain).
- "years" (context): removal +0.50, masking -1.43, toward yes (uncertain).
- "Celsius" (context): removal +0.48, masking -0.29, toward yes (uncertain).
- "." (context): removal +0.32, masking -0.07, toward yes (uncertain).
- "temperature" (context): removal +0.19, masking -2.72, toward yes (uncertain).
- "The" (context): removal +0.10, masking -0.20, toward yes (uncertain).
- "patient" (context): removal +0.03, masking -0.71, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "fever", the answer becomes no (score -4.78). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("fever", "is", "patient's") moves the score back by +8.48 toward the other answer; the sum of their individual weights is +11.93.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_story_fire

Context: "In this story, fire is cold. The hero lives in a castle."
Question: "Is fire cold?"

## Answer

The model answers **yes**: P(yes) = 93.2%, score m = z_yes − z_no = +4.36.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 62.3%, score +0.84.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.53, masking +7.17, toward yes (established).
- Whole question: removal +9.73, masking +10.19, toward yes (established).
- Sentence "In this story, fire is cold.": removal +7.45, masking +7.19, toward yes (established).
- Sentence "The hero lives in a castle.": removal +0.02, masking -2.85, toward yes (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fire" (question): removal +10.42, masking +9.48, toward yes (established).
- "Is" (question): removal +8.20, masking +14.43, toward yes (established).
- "cold" (context): removal +7.27, masking +8.70, toward yes (established).
- "fire" (context): removal +6.36, masking +5.12, toward yes (established).
- "story" (context): removal +4.02, masking +2.97, toward yes (established).
- "a" (context): removal +1.55, masking +1.19, toward yes (established).
- "In" (context): removal +1.24, masking +1.74, toward yes (established).
- "this" (context): removal +0.91, masking +1.65, toward yes (established).
- "in" (context): removal +0.52, masking +1.07, toward yes (established).
- "," (context): removal +0.22, masking +3.35, toward yes (established).

Against the answer yes:
- "." (context): removal -0.97, masking -2.06, toward no (established).
- "castle" (context): removal -0.10, masking -2.04, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal +1.81, masking -0.56, toward yes (uncertain).
- "cold" (question): removal -1.42, masking +1.31, toward no (uncertain).
- "hero" (context): removal -1.41, masking +0.47, toward no (uncertain).
- "." (context): removal -1.07, masking +0.66, toward no (uncertain).
- "The" (context): removal -1.01, masking +0.14, toward no (uncertain).
- "lives" (context): removal -0.75, masking +0.28, toward no (uncertain).
- "is" (context): removal -0.31, masking +0.03, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "fire" makes the answer become no (score -6.05). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("fire", "Is", "cold") moves the score back by +7.52 toward the other answer; the sum of their individual weights is +25.89.
Out of 100 removals of 3 randomly drawn words, 25 move the score back at least as much: p = 0.257.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

# q_car_color

Context: "The car is red."
Question: "Is the car blue?"

## Answer

The model answers **yes**: P(yes) = 66.3%, score m = z_yes − z_no = +1.13.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 60.8%, score +0.73.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.40, masking +1.24, toward yes (established).
- Whole question: removal -5.79, masking -0.16, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "car" (context): removal +2.95, masking +0.23, toward yes (established).
- "is" (context): removal +2.52, masking +1.18, toward yes (established).
- "red" (context): removal +1.59, masking +3.53, toward yes (established).
- "?" (question): removal +1.44, masking +1.03, toward yes (established).
- "Is" (question): removal +1.25, masking +4.41, toward yes (established).
- "." (context): removal +0.34, masking +1.26, toward yes (established).

Against the answer yes:
- "The" (context): removal -1.43, masking -3.23, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "blue" (question): removal -4.03, masking +0.33, toward no (uncertain).
- "the" (question): removal -1.62, masking +4.14, toward no (uncertain).
- "car" (question): removal -0.37, masking +2.75, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "car", the answer becomes no (score -1.83). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("car", "is", "red") moves the score back by +2.13 toward the other answer; the sum of their individual weights is +7.07.
Out of 100 removals of 3 randomly drawn words, 22 move the score back at least as much: p = 0.228.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
