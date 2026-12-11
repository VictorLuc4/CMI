# Step 7 — The concepts explained

*English translation of [noob-fr.md](noob-fr.md). The French version is the reference.*

This document is for an engineer who is new to neural networks and interpretability. It explains, in order, everything needed to understand the code of step 7 and its [README.md](README.md).

Step 7 evaluates the explanations of step 6. You should have read the [noob-en.md of step 6](../step_6/noob-en.md); its notions are recalled in a few sentences, with a link to their full explanation.

A glossary is at the end.

---

## 1. What step 7 does, in one sentence

Step 6 can write, for any yes/no question, a justification: "the model answers no, mostly because of *green*". Step 7 asks **whether this justification can be believed**. It puts it through five quantified tests, and stamps "unreliable" on those that fail one.

---

## 2. What to keep in mind from step 6

- **The score** \(m = z_\text{oui} - z_\text{non}\) (oui = yes, non = no): if positive, the model answers yes ([step 6, section 2](../step_6/noob-en.md#2-what-you-need-to-keep-in-mind)). We write \(s = +1\) if the answer is yes, \(-1\) if it is no.
- **The weight of a word** is \(w = m(x) - m(x \setminus \text{word})\), measured by removing the word (removal) or by replacing it with `<|pad|>` (masking) ([step 6, sections 5 and 6](../step_6/noob-en.md#5-the-weight-of-an-element)).
- **An established weight**: the two references give the same sign.
- **The check against chance**: we remove the designated words, then 100 times randomly drawn words, and compute a \(p\) value ([step 6, section 9](../step_6/noob-en.md#9-the-ranking-check-comparing-against-chance)).
- **Non-additivity**: two words removed together weigh less than the sum of their weights ([step 6, section 10](../step_6/noob-en.md#10-non-additivity)).

---

## 3. The cited factors

A step 6 justification lists many words. To evaluate it, we keep what it puts forward: its **cited factors** \(C\), the 3 heaviest established words that push toward the given answer (`explain.py`, lines 64 to 69).

```
t_door_1 : « The door is open. » / « Is the door open? » → yes
cited factors : « door », « open » (context), « open » (question)
```

"open" appears twice, because a word in the context and the same word in the question are two distinct occurrences in the input.

---

## 4. What is a faithful explanation?

An explanation is **faithful** if it describes what the model actually computed. An explanation can be plausible to a human ("no, because of the fraud") and false about the model, if the model did not use that word. Conversely, an explanation can be faithful and shocking ("no, because of the sentence about red cars").

Fidelity is not checked by asking someone's opinion: it is **measured**, by modifying the input and observing whether the model reacts as the explanation leads us to expect. Five measures, each one a precise question.

---

## 5. Sufficiency and necessity

If \(C\) really is what carries the answer:

- **keeping only \(C\)**, the answer should stay the same: this is **sufficiency**;
- **removing \(C\)**, the answer should collapse: this is **necessity**.

Both are expressed as a share of the original score (`explain.py`, lines 73 to 82):

\[
S = \frac{s \cdot m(\text{only } C)}{|m|}, \qquad N = \frac{s \cdot (m - m(x \setminus C))}{|m|}.
\]

Example, `t_door_1` (\(m\) positive, \(s = +1\)):

```
full input           : <bos> <state> The door is open . <q> Is the door open ? <opt> ...      m = +m0
only C               : <bos> <state> door open <q> open <opt> ...                               S = 0.66
without C            : <bos> <state> The is . <q> Is the ? <opt> ...                            N = 1.06
```

- \(S = 0.66\): the three words alone give back 66% of the score, in the same direction.
- \(N = 1.06\): removing them erases 106% of the score; the answer flips.

The delimiters and the options are never removed: without them, there would no longer be a question.

These two notions already existed in steps 3 and 4, for internal components of the model ([step 3, section 13](../step_3/noob-en.md#13-sets-necessity-and-sufficiency)). Here, they apply to words of the input.

---

## 6. Specificity, and the trap of short inputs

**Specificity** asks whether \(C\) weighs more than \(k\) arbitrary words. This is the check from step 6: its \(p\) value must be at most 0.05 (`explain.py`, line 83).

A trap appears on short inputs. The randomly drawn words are drawn from **all** the words, including those of \(C\). With \(n\) words and \(k\) cited words, the probability that a draw of \(k\) words contains at least one of them is:

\[
1 - \frac{\binom{n-k}{k}}{\binom{n}{k}}.
\]

\(\binom{n}{k}\) ("n choose k") is the number of ways to choose \(k\) words among \(n\). The numerator counts the draws that avoid all the cited words. Example with \(n = 15\), \(k = 3\):

\[
\binom{12}{3} = 220, \quad \binom{15}{3} = 455, \quad 1 - \frac{220}{455} \approx 0.52.
\]

So one draw in two itself removes a cited word, and makes the score drop almost as much. It becomes very hard to obtain \(p \le 0.05\). The README documents this as a limitation of the measure; the threshold is not changed because of it (see section 9).

---

## 7. Stability: comparing paraphrases

A **paraphrase** says the same thing with other words:

```
t_door_1 : « The door is open. »
t_door_2 : « The front door has been left open. »
t_door_3 : « Someone left the door open. »
```

If an explanation is faithful to the meaning of the question, paraphrases that receive the same answer should cite the same factors. We measure it as follows (`stability`, `report.py`, line 135):

1. take the cited factors of the explanation, in lowercase;
2. for each other paraphrase with the same answer, keep those that appear in its input;
3. count the share that it cites too;
4. stability is the average of these shares.

Example: `t_door_1` cites {door, open}. `t_door_2` contains "door" and "open", and cites {open, been}. The share taken up is 1/2. If `t_door_3` also gives 1/2, the stability is 0.5.

A word absent from a paraphrase is not counted against it: a sentence cannot be blamed for not citing a word it does not contain. Stability is **not measurable** when no paraphrase lends itself to the comparison, for example when no other one gives the same answer. It then counts as a failure.

---

## 8. Prediction: an intervention the explanation has never seen

A good explanation does not merely describe what was used to build it: it makes it possible to **predict** the effect of a new experiment. The explanation was built with removal and masking. We test it with a third intervention, **substitution**: we put another word in place of a cited factor (`substituted`, `elements.py`, line 176).

```
« The sky is green . »  →  « The sky is Friday . », « The sky is debt . », ... (10 words)
```

The replacement words are drawn from a **pool**: the 177 words of the inputs of the set (`pool`, `elements.py`, line 67). We average the 10 scores obtained. The explanation predicts that the score drops, that is, that it moves away from the given answer. The measure is the share of cited factors for which this is true (`explain.py`, lines 95 to 110).

A correct prediction is only worth something if it is not automatic. So we also measure the substitution of **non-cited** words: this is the **baseline**. If replacing any word made the score drop in 100% of cases, predicting "it drops" would prove nothing. The README finds 84.7% for the cited factors and 63.5% for the other words.

---

## 9. Thresholds set before measuring

A **threshold** turns a measure into a verdict: for example, necessity \(\ge 0.5\). The five thresholds are written in `doc/PLAN.md` before any measurement, and read in a single place in the code (`claims.py`, line 20). The function `passes` (line 34) says whether a value passes.

Why not choose them after seeing the results? Because one could then place them exactly where "it passes". The project's rule explicitly forbids this (widening a tolerance to make a test pass). A threshold set in advance, then applied, makes the verdict honest, even when it is harsh.

An explanation is **reliable** if it passes the five thresholds (`verdict`, `report.py`, line 157). Otherwise, its justification begins with:

```
**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a
fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.
```

(In English: "**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what made the model's score move, but they are not established as the causes of its answer.")

---

## 10. A versioned reference set

The **reference set** is the list of cases on which we evaluate (`cases.py`). It is:

- **new**: none of its cases was used to design the method, which avoids evaluating on what was tuned;
- **varied**: four categories (trivial, ambiguous, counterfactual, adversarial), to see where the method holds and where it breaks;
- **versioned**: it carries a version number (`VERSION = "1"`) and a **fingerprint**.

A **SHA-256 fingerprint** is a number of 64 hexadecimal digits computed from the content of a file. Changing a single letter of the file completely changes the fingerprint. By recording it with the results (`measure.py`, line 40), we guarantee that a reader knows exactly on which data they were obtained.

```
cases.py  ──SHA-256──►  7e0ce321c4757331…  (recorded in manifest.json)
```

---

## 11. The manifest and the replay

A result is verifiable only if a third party can redo it. `measure.py` writes a **manifest**, `outputs/manifest.json`, which contains everything needed:

- the model and its exact revision;
- the environment: system, versions, device;
- the version and fingerprint of the set;
- the inputs, the word pool, the seeds and the parameters;
- the thresholds.

`replay.py` plays the third party. It reads the manifest **alone**: it does not import `cases.py`, and none of the modules it uses imports it. Then it recomputes everything and compares with the recorded measures.

The comparison is made after a **JSON round trip** (`replay.py`, line 42): the result is written as JSON text and then read back. This compares the numbers as they are stored on disk. Python writes a float with enough digits to read it back exactly, so equality remains bit-for-bit equality.

The **documented tolerance** is zero, on the same device (MPS). Step 1 showed that the CPU gives slightly different results in the last bit ([step 1, section 16](../step_1/noob-en.md#16-floating-point-arithmetic-and-determinism)): a replay on CPU is not covered.

---

## 12. Reading the results

- `outputs/justifications/<id>.md`: the justification, with its **Fidélité** (Fidelity) section. It gives the five values, their thresholds and "passe" (passes) or "échoue" (fails).
- `outputs/report.md`: the summary, the verdicts by category, the answers of each group, the predictions and the criteria.
- `outputs/report.json`, key `decisions`: for each decision, the cited factors, the values, the thresholds passed and the stability details (key `compared`).

---

## 13. The files of the step

| File | Role |
|---|---|
| `cases.py` | The reference set, version 1: 16 groups of 3 paraphrases |
| `claims.py` | The thresholds and parameters (k, draws, seed, number of substitutions) |
| `instrument.py` | Model loading, serialization, copied loop (copied from step 6) |
| `elements.py` | Decisions, words, sentences, removal, masking, substitution, pool |
| `explain.py` | All the measures of a decision, without reading any data |
| `verify.py` | The three exactness checks |
| `measure.py` | The measures of the 48 decisions and the manifest |
| `replay.py` | The replay from the manifest alone |
| `report.py` | Stability, verdicts, justifications, number check, predictions, criteria |

---

## Glossary

- **Baseline**: success rate of a prediction when applied to arbitrary elements; serves as a point of comparison.
- **Binomial coefficient** \(\binom{n}{k}\): number of ways to choose \(k\) elements among \(n\).
- **Cited factors** \(C\): the 3 heaviest established words that push toward the answer.
- **Documented tolerance**: difference allowed during a replay; here zero, on the same device.
- **Fidelity**: agreement between an explanation and the computation actually performed by the model.
- **Fingerprint (SHA-256)**: number computed from the content of a file, which changes as soon as the file changes.
- **JSON round trip**: writing a value as JSON and then reading it back, to compare it as it is stored.
- **Manifest**: file that contains everything needed to replay the measures.
- **Necessity** \(N\): share of the score erased by removing the cited factors.
- **Not measurable**: measure that cannot be computed for a decision; it counts as a failure.
- **Paraphrase**: input that says the same thing with other words.
- **Pool**: words from which the replacements are drawn; here, the words of the inputs of the set.
- **Prediction**: share of the cited factors whose substitution makes the score drop.
- **Reference set**: versioned list of evaluation cases.
- **Reliable**: that passes the five fidelity thresholds.
- **Replay**: complete recomputation of the measures by a third party, from the manifest.
- **Specificity**: \(p\) value of removing the cited factors against random removals.
- **Stability**: share of the cited factors that the paraphrases with the same answer also cite.
- **Substitution**: putting another word in place of a word of the input.
- **Sufficiency** \(S\): share of the score recovered by keeping only the cited factors.
- **Threshold**: value that turns a measure into a verdict; set before measuring.
