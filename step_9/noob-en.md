# Step 9 — The concepts explained

*English translation of [noob-fr.md](noob-fr.md). The French version is the reference.*

This document is aimed at an engineer who is new to neural networks and interpretability. It explains, in order, everything needed to understand the code of step 9 and its [README.md](README.md).

It assumes you have read the `noob-en.md` files of steps [3](../step_3/noob-en.md), [4](../step_4/noob-en.md) and [8](../step_8/noob-en.md). Their notions are recalled in a few sentences, with a link to their full explanation.

A glossary is given at the end.

---

## 1. What step 9 does, in one sentence

Step 8 said: "the model answered no mostly because of *this sentence*". Step 9 follows this sentence **inside** the model. Through which components, and at which positions of the sequence, does its effect pass to reach the decision?

---

## 2. What to keep in mind

- **The score** \(m = z_\text{oui} - z_\text{non}\): positive, the model answers yes (`oui`); negative, no (`non`) ([step 6, section 2](../step_6/noob-en.md#2-what-you-need-to-keep-in-mind)).
- **The cited sentence**: the sentence of the file (case file) whose removal moves the score furthest back towards the other answer ([step 8, section 4](../step_8/noob-en.md#4-the-cited-sentence)). Its explanation received a verdict, « fiable » ("reliable") or « non fiable » ("unreliable"), after five tests ([step 8, section 5](../step_8/noob-en.md#5-the-five-tests-sentence-version)).
- **Masking**: replacing tokens with the padding token `<|pad|>`, which carries no meaning. The sequence keeps its length ([step 6, section 6](../step_6/noob-en.md#6-two-ways-of-removing-and-why-two)).
- **An intervention**: during the computation on one input, we replace the value at a point with the value it had on another input ([step 3, sections 3 and 4](../step_3/noob-en.md#3-intervening-replacing-a-value-during-the-computation)).
- **Denoising D and noising N**: the two directions of an intervention, as a share of the gap \(\Delta m\) between the two inputs ([step 3, section 5](../step_3/noob-en.md#5-two-directions-denoising-and-noising)).
- **A unit**: a component (the mixer or the MLP of a layer) taken at a position role. Example: the MLP of layer 0 of the head, at the markers, `head.0.mlp@marqueurs` (`marqueurs` = markers) ([step 3, section 6](../step_3/noob-en.md#6-units-a-component-at-a-position-role)).
- **Necessity, sufficiency, specificity, share of the model** of a set of units ([step 3, sections 13 to 15](../step_3/noob-en.md#13-sets-necessity-and-sufficiency)).
- **The greedy rule** and **the path intervention** ([step 4, sections 6 and 9](../step_4/noob-en.md#6-what-the-intervention-replaces-and-what-it-freezes)).

---

## 3. The problem of steps 2 to 4: two texts were needed

An intervention compares two computations. In steps 2 to 4, these two computations came from two **twin** texts, written by hand, that differed by only one word:

```
a : The sky is blue.   →  yes
b : The sky is green.  →  no
```

The two sequences had the same length, so each position of one corresponded to the same position of the other. This is what allows us to say "at position 5, replace the value of a with that of b".

But for a real decision, that of a loan file for example, nobody has written a twin. That was the blockage.

---

## 4. The generated pair: the decision, and the same without its sentence

The idea of step 9 is to **build** the twin from the decision itself. We take the real input \(x\), then mask the cited sentence to obtain \(x'\):

```
x  : … The applicant has two cats .  Should the loan be approved? …
x' : … <pad> <pad> <pad> <pad> <pad> <pad>  Should the loan be approved? …
```

The two sequences have the same length: masking replaces, it removes nothing. All the positions correspond, and the markers do not move. The tools of steps 3 and 4 then apply **as they are**.

It is `prepare` that builds the pair (`interventions.py`, line 110). It also checks that the only positions that differ are exactly those of the cited sentence.

The gap to explain is

\[
\Delta m = m(x) - m(x'),
\]

the masking weight of the cited sentence, already measured in step 8. `verify.py` checks that it is identical bit for bit to the one of step 8.

Example, `inv_strong_2` ("Is company A a good investment?"): the cited sentence is "Its chief executive enjoys sailing on weekends.".

```
m(x)  = -0.62   (answer no)
m(x') = +0.65   (without the sentence, the answer would be yes)
Δm    = -1.27
```

---

## 5. Six position roles

Each position receives a role, computed from the structure of the sequence (`role`, `interventions.py`, line 75):

| Role | Positions |
|---|---|
| `citée` (cited) | the tokens of the cited sentence, the only ones that differ between \(x\) and \(x'\) |
| `contexte` (context) | the tokens of the other sentences of the file |
| `question` | the tokens of the question |
| `options` | the texts of the two options ("false: no, …", "true: yes, …") |
| `marqueurs` (markers) | the two `<|mask|>` tokens, where the head reads the decision |
| `délimiteurs` (delimiters) | the start of the sequence and the tokens that separate the segments |

36 components × 6 roles give **216 units**.

---

## 6. Why the sentence "travels"

The model is **bidirectional**: at each attention layer, each position can read all the others. The information of the cited sentence therefore starts from its own positions and is copied, layer after layer, to other positions, all the way to the markers.

The components do not all have the same reach:
- an **MLP** computes position by position, and mixes nothing;
- a short **convolution** reads only its immediate neighbours;
- an **attention** can fetch information from anywhere.

This is why the units at the `citée` role of the first layers (which read the sentence where it is written) and the units at the `marqueurs` of the last layers (which carry the decision) are the two ends of the path.

A useful detail: the convolution of layer 0 sees only three positions on each side. At a position far from the cited sentence, its output is exactly the same in \(x\) and in \(x'\). The intervention then changes nothing, and the **exact shortcut** avoids the pass ([step 3, section 10](../step_3/noob-en.md#10-the-exact-shortcut)).

---

## 7. The circuit of a single decision

In step 4, we looked for a circuit **common** to 16 pairs, and it covered 95% of the model. Here, we look for one circuit **per decision**, with the same greedy rule (`greedy`, `circuit.py`, line 29):

1. we start from the empty set;
2. at each round, we try adding each of the remaining units, and keep the one that gives the largest **sufficiency** \(S\);
3. we stop as soon as \(S \ge 0.80\).

At each round, we keep the best unit, even if none makes \(S\) rise: sufficiency can therefore drop from one round to the next, then jump back up at once when a path is completed. For `log_stock_1`, it goes down from 0.614 to 0.303 over the last rounds, then jumps to 1.323.

The sufficiency of a set \(H\) is measured as follows: all the units **outside** \(H\) receive their value from \(x'\), as if they had never seen the sentence. Only the units of \(H\) still see the sentence. We look at what share of \(\Delta m\) survives:

\[
S(H) = \frac{m(x \leftarrow x' \text{ outside } H) - m(x')}{\Delta m}.
\]

For `inv_strong_2`, the search stops at 24 units, with \(S = 0.817\). The first units added bring almost nothing on their own: \(S\) stays close to 0 during the first four rounds. A path is only useful if it is complete, from the start to the decision. This is the **non-additivity** already seen in step 6 ([section 10](../step_6/noob-en.md#10-non-additivity)), this time inside the model.

Each round tries up to 216 units, at about 32 ms per pass, that is nearly 7 seconds. A circuit of 24 units therefore takes a few minutes; a circuit of 170 units, more than 25 minutes.

---

## 8. Measuring the circuit found

`circuit_measures` (`circuit.py`, line 67) measures:

- **necessity** \(N\): we deprive all the units of the circuit of the sentence. What share of \(\Delta m\) disappears?
- **reproduction**: does the circuit alone keep the answer of \(x\)?
- **inversion**: does neutralising the circuit give the answer of \(x'\)?
- **the share of the model**: the cells (component, position) covered, out of the 36 × L cells of the computation. A unit at the markers covers only 2 positions: it weighs little in this share;
- **specificity**: we draw 100 sets of the same size outside the circuit (seed 0), and measure their necessity. The value

\[
p = \frac{1 + \#\{\text{random sets that erase at least as much}\}}{101}
\]

is small if the circuit does clearly better than chance. If the circuit exceeds 108 units, half of 216, there are not enough units left outside it to draw sets of the same size. The specificity is then **undefined**, and the report says so.

For `inv_strong_2`:

```
24 units, 4.6% of the computation
S = 81.7%   N = 99.7%
p = 0.218 : 21 random sets out of 100 erase at least as much
```

**Why necessity does not discriminate.** Depriving of the sentence any set that contains a few late writes at the markers is enough to erase everything. Many random sets manage it, and this is why \(p\) is not small. Step 3 had already observed this: necessity saturates ([step 3 README](../step_3/README.md#what-this-implies-for-step-4)). Sufficiency, on the other hand, is demanding: the units outside the circuit no longer see the sentence at all.

---

## 9. Edges and the graph

A circuit says **which** units carry the effect, not **how** they pass it to one another. Edges say that. The path intervention of step 4 (`path_run`, `paths.py`, line 96) measures the effect that passes through a single path from a sender to a receiver, freezing all the others.

We measure three kinds of edges (`circuit_edges`, `paths.py`, line 161):

1. **from the cited sentence to each unit of the circuit**: who reads the sentence?
2. **between units of the circuit**, in the direction of the computation: who passes the effect to whom?
3. **from each unit to the decision**: who writes directly what the head reads at the markers?

The number of edges of the second kind grows as the square of the circuit size: 320 edges for 24 units, more than 14,000 for 169.

The **graph** of a decision gathers these nodes and edges, each with its D and its N. It is written in JSON, for a machine, and in Markdown, for a human (`graph_of` and `graph_md`, `report.py`, lines 86 and 96).

For `inv_strong_2`:

```
cited sentence ──D 148.3%──▶ trunk.0.conv@citée        (reads it at its positions)
              …
head.0.mlp@marqueurs ──N 73.0%──▶ decision             (the strongest direct write)
head.1.mlp@marqueurs ──N 21.8%──▶ decision
```

A D of 148% means that this single path restores more than the whole gap. This is non-additivity again: the other paths pull in the opposite direction.

---

## 10. The justification supplement

The step 8 justification is taken word for word. `section` (`report.py`, line 119) adds to it « Par où passe l'effet de la phrase citée » ("Where the effect of the cited sentence passes"). This section gives, in plain words:
- the gap being followed;
- the size, the share, the sufficiency, the necessity and the specificity of the circuit;
- the three units that read the sentence the most, and the three strongest direct writes.

Every number in this section is found in the decision's measurements (`allowed_numbers`, `report.py`, line 168). An invented number would make the report fail.

---

## 11. Principles? The overlap between circuits

"On what principles does the decision rest" asks for more than one circuit per decision: mechanisms must **recur** from one decision to another. We measure this with the **Jaccard index** of two circuits:

\[
J(A, B) = \frac{|A \cap B|}{|A \cup B|}.
\]

Example: if \(A\) has 10 units, \(B\) has 12, and 6 are shared, then \(J = 6 / (10 + 12 - 6) = 6/16 = 0.375\). It is 1 for two identical circuits, and 0 for two circuits with no unit in common.

Prediction P4 compares the median Jaccard of pairs of decisions **from the same domain** (two logistics files, for example) with that of pairs from **different domains**.

---

## 12. Rank correlation

To know whether two quantities rise together, the circuit size and \(|\Delta m|\) for example, we can compare their **ranks** rather than their values. We sort the decisions by circuit size, then by \(|\Delta m|\), and measure how similar the two rankings are. This is the **Spearman correlation** (`spearman`, `report.py`, line 203).

Example with three decisions:

```
decision   size     rank   |Δm|   rank
A            24      0     1.27     1
B            28      1     1.02     0
C           209      2    11.69     2
```

The two rankings are almost the same: only A and B are swapped. The correlation is 1 if the rankings are identical, −1 if they are reversed, and around 0 if they have nothing to do with each other. On the 11 decisions of the step, it is 0.78.

---

## 13. The replay without the search

`replay.py` starts again from the manifest alone: the context, the question, the positions of the cited sentence and the circuit found. It rebuilds the pair, then recomputes the scores, the 216 effects, the circuit measurements and all the edges. It compares them bit for bit with the recorded measurements.

It does not redo the greedy search. That is the procedure that **chooses** the circuit, it takes several hours, and its result is an input of the replay. We still check that the recomputed sufficiency is exactly the one at the end of the search.

---

## 14. The files produced, and how to read them

| File | Content |
|---|---|
| `outputs/verify.json` | The six exactness checks, per decision |
| `outputs/measures/<id>.json` | For each decision: the scores, the 216 effects; for the reliable ones, the circuit, the search history, the measurements and the edges |
| `outputs/manifest.json` | Everything needed to replay |
| `outputs/replay.json` | The result of the replay, per decision |
| `outputs/graphs/<id>.json`, `<id>.md` | The graph of a reliable decision |
| `outputs/justifications/<id>.md` | The step 8 justification and the added section |
| `outputs/report.json`, `report.md` | Summary, comparison, predictions, criteria |

---

## 15. The files of the step

| File | Role |
|---|---|
| `claims.py` | Parameters, thresholds and predictions, fixed before the measurement |
| `source.py` | Reading of the decisions and justifications of step 8 |
| `instrument.py` | Copied trunk loop, with its named points |
| `elements.py` | Splitting into words and sentences, masking |
| `interventions.py` | Generated pair, roles, interventions, set measurements |
| `paths.py` | Nodes, path intervention, edge rule |
| `circuit.py` | Effects per unit, greedy search, circuit measurements, edges |
| `verify.py` | The six exactness checks |
| `measure.py` | All the measurements, then the manifest |
| `replay.py` | The replay from the manifest |
| `report.py` | Graphs, justifications, comparison, predictions, criteria |

---

## Glossary

- **Edge**: a path from a node to a later node of the computation, measured by a path intervention.
- **Circuit of a decision**: the smallest set found by the greedy rule which, seeing the cited sentence on its own, restores at least 80% of its effect.
- **Graph of a decision**: the cited sentence, the units of the circuit and the decision, linked by the measured edges.
- **Spearman correlation**: similarity between two rankings, from −1 (reversed) to 1 (identical).
- **Jaccard index**: size of the intersection of two sets divided by that of their union.
- **Generated pair**: the real input and the same input where the cited sentence is masked.
- **`citée` role** (cited): the positions of the tokens of the cited sentence.
- **Saturation of necessity**: many different sets erase the whole effect, which makes necessity not very discriminating.
- **Undefined specificity**: a circuit of more than half of the units cannot be compared with sets of the same size taken outside it.
