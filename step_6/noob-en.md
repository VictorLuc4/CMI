# Step 6 — The concepts explained

*English translation of [noob-fr.md](noob-fr.md). The French version is the reference.*

This document is written for an engineer who is new to neural networks and interpretability. It explains, in order, everything needed to understand the code of step 6 and its [README.md](README.md).

Step 6 uses few notions from steps 2 to 5: it does not look inside the model. It is enough to have read the `noob-en.md` files of steps [0](../step_0/noob-en.md) and [1](../step_1/noob-en.md). The notions that come from them are recalled in a few sentences, with a link to their full explanation.

A glossary is given at the end.

---

## 1. What step 6 does, in one sentence

We ask the model a yes/no question, with a context, and we want to know **why** it answers yes or no. For each piece of the input (a word, a sentence, the question, the whole context), we remove that piece, run the model again, and look at how much the answer moves.

---

## 2. What you need to keep in mind

- **Tokens.** The text is cut into pieces, each converted into an integer, its id. "The sky is blue." becomes for example `The`, `Ġsky`, `Ġis`, `Ġblue`, `.`. The `Ġ` marks a space in front of the piece ([step 0, section 7](../step_0/noob-en.md#7-tokenization-from-text-to-numbers)).
- **Forward pass.** We give the list of ids to the model. It computes, layer after layer, and produces numbers as output ([step 0, section 9](../step_0/noob-en.md#9-the-forward-pass)).
- **How d1 asks a yes/no question.** The input sequence is built as follows ([step 0, section 11](../step_0/noob-en.md#11-how-d1-asks-a-yesno-question)):

  ```
  <bos> <state> context <q> question <opt> <mask> false </opt> <opt> <mask> true </opt> <decide>
  ```

  The `<...>` are special tokens, delimiters. Each option carries a **marker** `<mask>`. The model produces one number, a **logit**, at each marker.
- **Logits and softmax.** Two logits \(z_\text{non}\) and \(z_\text{oui}\) (no and yes) become two probabilities through the softmax ([step 0, section 12](../step_0/noob-en.md#12-from-logits-to-probabilities-the-softmax)).
- **The decision score** is \(m = z_\text{oui} - z_\text{non}\). If \(m > 0\), P(yes) > 0.5 and the model answers yes. The larger \(|m|\), the more confident it is. With the calibration temperature for yes/no questions, \(T = 1.67\) (read from `model.config.temperatures`), we have \(\text{P(yes)} = 1 / (1 + e^{-m/T})\). For example, \(m = +1.02\) gives P(yes) = 64.9%, and \(m = 0\) gives 50%.
- **Bit-identical.** Two computations give exactly the same floating-point numbers, not just close numbers ([step 1, section 16](../step_1/noob-en.md#16-floating-point-arithmetic-and-determinism)).

---

## 3. Explaining a decision: what are we talking about?

An explanation "because the context says the sky is green" is a **causal** claim: without that information, the answer would have been different. To check it, we do not ask the model to explain itself: d1 cannot write, it only outputs two numbers. We **intervene**: we modify the input and observe the output.

Steps 2 to 5 intervened by comparing two handwritten, almost identical texts ("The sky is blue." versus "The sky is green."). That answers "what distinguishes these two texts?", not "why this answer?". Step 6 works with **a single text**: the user's.

---

## 4. Elements: cutting the input into pieces

An **element** is a group of tokens whose effect we measure. There are four kinds, all computed by `elements.py` from the structure of the sequence, never from its content:

1. **Words** (`words`, [elements.py](elements.py)). In the context and then in the question, we go through the non-special tokens. A token starts a new word:
   - if it is the first of the segment;
   - if it carries the space prefix `Ġ`;
   - if it is made only of punctuation;
   - or if the previous token was only punctuation.

   A token made of a single space attaches to the next word. For example:

   ```
   tokens : The | Ġsky | Ġis | Ġblue | .     Ġbank | rupt     Ġpatient | 's
   words  : The | sky  | is  | blue  | .     bankrupt         patient's
   ```

2. **The sentences of the context** (`sentences`). A sentence ends on a punctuation word that contains `.`, `!` or `?`. A JSON object, which contains none of them, forms a single sentence.
3. **The whole question**: all non-special tokens between `<q>` and the first option.
4. **The whole context**: all non-special tokens between `<state>` and `<q>`.

Special tokens (delimiters, markers) are never removed: without them, the model would no longer know where the question is nor where to read its answer.

---

## 5. The weight of an element

We write \(x\) for the original input and \(x \setminus E\) for the input without element \(E\). The **weight** of \(E\) is:

\[
w(E) = m(x) - m(x \setminus E).
\]

- If \(w > 0\), removing \(E\) **lowers** the score. \(E\) was therefore pushing toward yes.
- If \(w < 0\), removing \(E\) **raises** the score. \(E\) was pushing toward no.

Example taken from `sky_b`, with the context "The sky is green." and the question "Is the sky blue?":

```
m(x)                    = +1.02   (yes, P(yes) = 64.9%)
m(x without "green")    = +5.40
w("green")              = 1.02 − 5.40 = −4.38   → "green" was pushing toward no
```

Without "green", the model is much more confident that the sky is blue. "green" was therefore pulling toward no, but not enough to change the answer.

---

## 6. Two ways of removing, and why two

Removing a word from a text is not an obvious operation for a neural network. The step uses two of them, which we call **baselines**:

- **Removal** (`removed`): the tokens disappear, and the sequence gets shorter. Everything that follows shifts by one or more positions, the markers too. `markers_of` ([instrument.py](instrument.py)) finds them again by their id.

  ```
  before : <bos> <state> The Ġsky Ġis Ġgreen . <q> Is Ġthe Ġsky Ġblue ? <opt> <mask> ...   (markers at 14 and 26)
  after  : <bos> <state> The Ġsky Ġis . <q> Is Ġthe Ġsky Ġblue ? <opt> <mask> ...          (markers at 13 and 25)
  ```

  The text of each option is written by the model's code, for example "false: no, the statement does not hold". It is never removed.

- **Masking** (`masked`): the tokens are replaced by `<|pad|>`, the model's padding token (id 0). The sequence keeps its length and its positions.

  ```
  after  : <bos> <state> The Ġsky Ġis <|pad|> . <q> Is Ġthe Ġsky Ġblue ? <opt> <mask> ...  (markers at 14 and 26)
  ```

Neither of the two is a "perfect absence". Removal produces a grammatically damaged text ("The sky is ."). Masking introduces a token that the model has never seen in the middle of a sentence. We therefore compute both weights, \(w_R\) (removal) and \(w_M\) (masking), and we only trust a direction if the two agree (`status`, [elements.py](elements.py)):

| \(w_R\) | \(w_M\) | Status |
|---|---|---|
| −4.38 | −5.03 | **established** (`etabli`): same sign, both above \(10^{-4}\) |
| −2.09 | +0.52 | **uncertain** (`incertain`): opposite signs |
| \(2 \cdot 10^{-5}\) | \(3 \cdot 10^{-5}\) | **null** (`nul`): both below the threshold |

The threshold of \(10^{-4}\) comes from step 1: below it, a score difference is not interpreted ([step 1, section 18](../step_1/noob-en.md#18-numerical-noise)).

---

## 7. Why not simply retype the text without the word?

We could write "The sky is ." and call the API. But the API **re-tokenizes** the text, and the way neighbouring words are cut can then change. We would no longer know whether the effect comes from the removed word or from the new cutting.

The step therefore works directly on the list of ids, with a **copied loop** of the model (`forward`, [instrument.py](instrument.py)). It is the same computation, operation by operation, as the original model, but it accepts any list of ids. Step 3 introduced it to intervene inside the model ([step 3, section 7](../step_3/noob-en.md#7-the-entry-point-copying-the-trunk-loop)). Here, no internal intervention is made: the loop is reduced to its computation.

`verify.py` checks three things, bit for bit, for each of the 90 decisions:

1. the copied loop gives back the API's probabilities;
2. a sequence where nothing is removed gives back the same score;
3. removing all the tokens of the context gives exactly the sequence that the API builds for an empty context, and the same probabilities.

The third check guarantees that the "score without context" in the justifications is the one the API would really give if the question were asked without context.

---

## 8. The role of the context

We compare \(m(x)\) to the score without context, \(m_\varnothing\).

- If the signs differ, **the context flips the answer**. For example, in `q_package`, the question "Did the package arrive on time?" gets P(yes) = 92.4% without context. With "The package did not arrive on time.", it gets 1.3%.
- If they are the same, the model would have answered the same way without context: the context only strengthened or weakened its answer.

This is the most robust piece of information in a justification. It is bit-exact (check 3) and does not depend on any choice of baseline, since an empty context is a normal input for the model.

---

## 9. The ranking check: comparing against chance

A justification ranks the words from heaviest to lightest. Is this ranking better than chance? We test it (`explain`, [weights.py](weights.py)):

1. We take the \(k = \min(3, n)\) heaviest established words that push toward the given answer.
2. We remove them **together** and measure the **retreat** of the score toward the other answer:
   \[
   \text{retreat} = s \cdot (m(x) - m(x \setminus \text{the } k \text{ words})), \quad s = +1 \text{ if the answer is yes, } -1 \text{ otherwise.}
   \]
   A positive retreat means we move away from the given answer.
3. We repeat 100 times, removing \(k\) words **drawn at random** among all words. The generator is `random.Random(0)`: seed 0 makes the draws identical at each run.
4. We compute a **p-value**:
   \[
   p = \frac{1 + \#\{\text{draws whose retreat} \ge \text{that of the } k \text{ words}\}}{101}.
   \]

Example: if 2 draws out of 100 do at least as well, \(p = 3/101 \approx 0.030\). A small p-value means that chance rarely does as well: the ranking points to truly heavy words. We set the threshold at 0.05: above it, the ranking is not supported. We add 1 to the numerator and to the denominator so that \(p\) is never exactly 0 with only 100 draws. The notion of comparing against chance is presented in [step 3, section 14](../step_3/noob-en.md#14-specificity-comparing-to-chance).

---

## 10. Non-additivity

If the weights added up, removing together two words of weight +2 and +3 would make the score retreat by 5. In practice, the joint retreat is often much smaller than the sum.

```
sky_b : individual weights of "?", "blue", "sky"  →  sum      9.53
        removal of the three together             →  retreat  4.41
```

The network is not a sum of independent contributions. Removing "blue" already changes the way the rest of the sentence is read, so that removing "sky" afterwards no longer costs as much. The README gives the median of the ratio "joint retreat / sum" over the decisions: 0.456.

---

## 11. The flip

We remove the words that support the answer, from heaviest to lightest, one more each time, until the sign of \(m\) changes. We report the removed words. Example from `q_invest_mixed`:

```
m(x) = −0.83 (no). We remove "Z" (the heaviest toward no): m = +0.15 → the answer becomes yes.
```

This is a **greedy** search: it always takes the choice that looks best at the moment, without going back. It does not guarantee the smallest set of words that flips the answer.

---

## 12. The predictions and the chance baseline

As in the previous steps, the predictions are written in `doc/PLAN.md` **before** any measurement ([step 3, section 16](../step_3/noob-en.md#16-writing-the-hypotheses-before-the-results)). This way, we cannot adjust what we predict to what we observed.

A share "greater than half" does not always mean much. It must be compared with what chance would give:

- **P1** requires that the modified word in a pair be the heaviest of its segment. A segment has about 6 words: by chance, we would be right about once in 6. Over 70 texts, we expect 11.6 successes by chance; we observe 40. That is clearly better.
- **P2** requires that the heaviest sentence be the decisive sentence, among two sentences. By chance, we are right once in two. We expect 4.5 successes out of 9; we observe 5. That is not better than chance, even though the share exceeds half.

---

## 13. The written justification

`report.py` writes, for each decision, a file `outputs/justifications/<id>.md` from a **template**: fixed sentences, filled in with the numbers from the measurements. No number is written by hand. It contains seven parts: Réponse (Answer), Rôle du contexte (Role of the context), Éléments qui ont pesé (Elements that weighed), Éléments incertains (Uncertain elements), Bascule (Flip), Contrôle du classement (Ranking check), Limite (Limitation).

To check that no number is invented, `report.py` proceeds in three stages:

1. it extracts all the numbers from the text, except those in the input text quoted between « … » quotation marks;
2. it computes all the possible ways of writing the decision's measurements;
3. it fails if a number in the text is not one of them.

The **Limite** (Limitation) part recalls that the weights describe the model's computation (what made its score move), not the correctness of its answer. If the model answers yes to "Can fish fly?", the justification will honestly say what it relied on. It does not make the answer correct.

---

## 14. The files produced, and how to read them

| File | Content |
|---|---|
| `outputs/verify.json` | The three accuracy checks, per decision, and the environment |
| `outputs/weights.json` | All the measurements, per decision: score, context, question, sentences, words (with `w_removal`, `w_mask`, `status`, `toward`), check, flip, modified words of the pair |
| `outputs/justifications/<id>.md` | The justification of one decision |
| `outputs/justifications.md` | The 90 justifications one after the other |
| `outputs/report.md`, `report.json` | Summary, P(yes) without context per question, predictions, criteria |

To read a word in `weights.json`: `"w_removal": -4.38` means that removing it raises the score by 4.38, so it was pushing toward no. `"toward": false` means it was pushing against the given answer.

---

## 15. The files of the step

| File | Role |
|---|---|
| `cases.py` | The data: the 35 copied pairs and the 20 new questions |
| `instrument.py` | Model loading, serialization, reduced copied loop, `markers_of` |
| `elements.py` | List of decisions, cutting into words and sentences, removal, masking, score, status |
| `verify.py` | The three accuracy checks |
| `weights.py` | The weights, the role of the context, the ranking check and the flip |
| `report.py` | The justifications, the number check, the predictions and the criteria |

---

## Glossary

- **Baseline**: the way of "removing" an element (removal or masking).
- **Chance baseline**: the number of successes we would expect if the choice were made at random; used to judge a prediction.
- **Decision score** \(m = z_\text{oui} - z_\text{non}\): positive, the model answers yes.
- **Element**: group of tokens whose weight we measure (word, sentence, question, context).
- **Established, uncertain, null**: status of a weight according to the agreement of the two baselines.
- **Flip**: set of words whose removal changes the answer; here found by a greedy search.
- **Greedy**: taking at each step the best immediate choice, without going back.
- **Marker**: `<mask>` token of an option, where the model produces the logit of that option.
- **Masking**: replacing the tokens of an element by `<|pad|>`, without changing the length.
- **Non-additivity**: the weight of several elements removed together is not the sum of their individual weights.
- **Padding token (`<|pad|>`)**: token intended to complete sequences of different lengths; used here for masking.
- **p-value**: (corrected) share of random draws that do at least as well; when small, the result is not due to chance.
- **Removal**: deleting the tokens of an element; the sequence gets shorter.
- **Retreat**: movement of the score toward the other answer when words are removed.
- **Role of the context**: comparison of the score with and without context.
- **Seed**: number that fixes the sequence of draws of a random generator, so that it can be replayed.
- **Template**: fixed sentence whose blanks are filled in with measured numbers.
- **Weight** \(w(E) = m(x) - m(x \setminus E)\): positive, the element was pushing toward yes; negative, toward no.
