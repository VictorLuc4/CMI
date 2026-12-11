# Step 2 — The concepts explained

*English translation of [noob-fr.md](noob-fr.md). The French version is the reference.*

This document is for an engineer who is new to neural networks and interpretability. It explains, in order, everything you need to know to understand the code of step 2 and its [README.md](README.md).

It assumes you have read the [noob-en.md of step 0](../step_0/noob-en.md) and the [noob-en.md of step 1](../step_1/noob-en.md). The notions that come from them are recalled in a few sentences, with a link to their full explanation.

A glossary is at the end.

---

## 1. What step 2 does, in one sentence

We take two almost identical inputs, one to which we would answer *yes* and the other *no*, and we measure **where, inside the model, the difference between the two decisions flows**: which layers, which attention heads, which positions of the sequence.

We do not prove anything yet: we point out **suspects**. Step 3 will test them by intervening on the model.

---

## 2. What to keep in mind from the previous steps

- **The decision metric** $m = z_\text{true} - z_\text{false}$. It is the difference between the two logits that the model produces for a yes/no question. It is positive when the model answers *yes*, negative when it answers *no*, and it entirely determines the probability ([step 0, section 12](../step_0/noob-en.md#12-from-logits-to-probabilities-the-softmax)).
- **The residual stream.** At each position of the sequence, a vector of 1024 numbers that each layer reads and then complements by addition ([step 1, section 3](../step_1/noob-en.md#3-the-residual-stream-the-shared-whiteboard)). What layer $i$ receives is called `trunk.{i}.resid_pre`; what it has after its mixer, `trunk.{i}.resid_mid`.
- **The mixers** move information between positions. The rest of the computation is done position by position.
  - **The short convolution** connects a position only to its two neighbors ([step 1, section 6](../step_1/noob-en.md#6-the-short-convolution-each-position-only-sees-its-neighbors)).
  - **Attention** connects all positions to each other, with 16 **heads** working in parallel on 64 numbers each ([step 1, section 7](../step_1/noob-en.md#7-attention-each-position-can-read-all-the-others)). The attention layers of the trunk are 2, 5, 8, 10, 12 and 14.
- **The MLP and the normalizations** work position by position: they never mix two positions ([step 1, section 5](../step_1/noob-en.md#5-the-mlp-a-position-by-position-computation)).
- **The decision head** adds a question-type vector, applies two transformer layers, extracts the two `<mask>` positions (the **markers**, one per option), then scores them ([step 1, section 8](../step_1/noob-en.md#8-the-decision-head)).
- **A hook** is a function that PyTorch calls every time a module is run. It can read a value, or replace it by returning a new one ([step 1, section 9](../step_1/noob-en.md#9-hooks-placing-sensors-without-touching-the-engine)).
- **The gradient** tells how much the metric would react to a very small change of an internal quantity. It is a **local** piece of information, valid near the point where it was computed ([step 1, section 12](../step_1/noob-en.md#12-the-gradient-the-sensitivity-of-the-decision)). PyTorch's **autograd** computes it using the chain rule of differentiation ([step 1, section 13](../step_1/noob-en.md#13-autograd-how-pytorch-computes-gradients)).
- **The numerical noise** on the metric reaches 5.1e-5. No effect smaller than 1e-4 is therefore interpreted ([step 1, section 18](../step_1/noob-en.md#18-numerical-noise)).
- **Non-intrusion.** Reading the model must not change what it computes. We compare two passes:
  - (a), the public API alone;
  - (c), our entry point without gradient, with or without reading hooks.

  They must give bit-identical probabilities, that is, exactly the same floating-point numbers ([step 1, section 16](../step_1/noob-en.md#16-floating-point-arithmetic-and-determinism)). Step 2 duplicates the instrumentation, so it repeats this check on its own cases (`side_checks`, `verify.py`, line 90).
- **The change of path in gradient mode.** On MPS, enabling the gradient makes attention go through a different computation, which differs by a few 1e-5 ([step 1, section 17](../step_1/noob-en.md#17-when-pytorch-changes-computation-path-without-warning)).

---

## 3. Attribution is not causality

There are two ways to find out where water flows in a network of pipes:

- **measure the flow rate** in each pipe while the water is running;
- **close a valve** and see what stops flowing.

The first is an **attribution**: we split the observed effect among the components, without modifying anything. The second is an **intervention**: we modify the system and observe the consequence.

Step 2 only does attribution. An attribution can be wrong about the role of a component, for example if two paths compensate each other. Only an intervention (step 3) allows us to say "this component is **necessary** for the decision". That is why the README speaks of **candidates** and **hypotheses**, never of causes.

---

## 4. The counterfactual pair

A **counterfactual** is a version of an input in which a single detail has been changed: "what if the sky had been green?". A **counterfactual pair** brings together the input and its counterfactual. In `cases.py`, each pair has two sides:

- **a**, the variant to which a human would answer *yes*;
- **b**, the one to which they would answer *no*.

For example, for the pair `sky`:

```
a : context "The sky is blue."    question "Is the sky blue?"    m(a) = +9.904
b : context "The sky is green."   question "Is the sky blue?"    m(b) = +1.021
```

We write $\Delta m = m(a) - m(b)$, here $+8.883$. This is **the quantity we are trying to explain**: why is the metric 8.883 higher for "blue" than for "green"?

A pair is analyzed only if $|\Delta m| \geq 0.01$ (`MIN_ABS_DELTA`, `verify.py`, line 49). Indeed, completeness will be checked at 1% of |Δm| (section 8). For |Δm| = 0.01, 1% is 1e-4, just above the noise. Below that, the check would be about noise.

**The inversion.** If $m(a)$ and $m(b)$ have opposite signs, the model's decision flips between the two inputs. Here, both are positive: the model answers *yes* in both cases, simply with less confidence for "green". The pair `sky` therefore does not flip the decision. The code computes this from the metrics (`verify.py`, in `main`), without assuming anything in advance.

An inversion can also go "the wrong way". For the pair `weight` ("The box weighs 30 kg.", "Does the box weigh more than 10 kg?"), the model answers *no* to a and *yes* to b. It is wrong on both.

**The alignment.** To compare a and b position by position, position 5 of a and position 5 of b must play the same role. The function `alignment` (`verify.py`, line 69) therefore checks:

- that the two sequences have **the same length** and **the same marker positions**;
- that at each position, the **segment** (context, question, option) is the same;
- that the tokens that differ are **never special tokens** (delimiters, markers).

The **changed positions** are computed by comparing the tokens, never written by hand. For `sky`, it is position 5 alone (`Ġgreen` → `Ġblue`). The `Ġ` is the way the tokenizer marks a space before the word ([step 0, section 7](../step_0/noob-en.md#7-tokenization-from-text-to-numbers)).

---

## 5. Why the gradient alone is not enough

A first idea would be to measure, for each component X, "gradient × change":

$$\text{first order}(X) = g(a) \cdot \big(X(a) - X(b)\big)$$

where $g(a) = \partial m / \partial X$ is the gradient computed at a. This is the **first-order approximation**, or linear approximation: we act as if the metric varied in a straight line between b and a.

The problem: the gradient is **local**. Take a function of one variable, $f(x) = x^3$, between $b : x = 0$ and $a : x = 1$.

- The true difference is $f(1) - f(0) = 1$.
- The gradient at a is $f'(1) = 3$. The first order therefore predicts $3 \times (1 - 0) = 3$: it overestimates by a factor of 3.
- The gradient at b is $f'(0) = 0$. From b, the first order would predict 0.

Neither of the two recovers the real difference, because the slope changes along the way. In the model, it is worse: there are thousands of dimensions, saturations and ReLUs. The README measures that the first order, summed over the embedding, predicts between −173% and +54% of the true difference, depending on the pair.

The solution is to **follow the slope all along the path** between b and a, instead of taking it at a single point.

---

## 6. The path between the two inputs

### Words cannot be interpolated

Tokens are integers: there is no token "half green, half blue". On the other hand, each token is first transformed into an **embedding vector** of 1024 numbers ([step 0, section 8](../step_0/noob-en.md#8-the-embedding-from-ids-to-vectors)). These vectors, in contrast, can be mixed.

### Interpolation

We write $e_a$ and $e_b$ for the embeddings of the two sequences, of shape `(L, 1024)`. For a number $\alpha$ between 0 and 1, we build

$$e(\alpha) = (1 - \alpha)\, e_b + \alpha\, e_a.$$

Example with vectors of 2 numbers: $e_b = [1, 0]$ and $e_a = [0, 2]$.

| α | e(α) |
|---|---|
| 0 | [1, 0] = e_b |
| 0.25 | [0.75, 0.5] |
| 0.5 | [0.5, 1] |
| 1 | [0, 2] = e_a |

At the positions that do not differ between a and b, we have $e_a = e_b$, so $e(\alpha) = e_b$ for every α: **only the changed positions move** along the path.

At the endpoints, the formula gives back **exactly** the real inputs: for α = 0, $(1 - 0) \cdot e_b + 0 \cdot e_a$ equals $e_b$ bit for bit, because multiplying by 0 gives exactly 0 in floating point. This is criterion 3: the metric of the path at α = 0 (resp. 1) must be bit-identical to that of an ordinary pass on b (resp. a).

### How we impose it on the model

We do not modify the model's code. We attach an **output hook** to the embedding table, which returns $e(\alpha)$ instead of what the table computed (`attribution.py`, lines 91 to 95):

```python
def interpolate(module, args, output):
    return ((1 - alpha) * e_b + alpha * e_a).requires_grad_(True)
handle = model.encoder.embed_tokens.register_forward_hook(interpolate)
```

Two details:

- **`requires_grad_(True)`.** $e(\alpha)$ is built from constants. Without this mark, autograd would not know that it must track derivatives starting from it. The mark makes it a **leaf** of the computation graph: a starting point from which we can differentiate.
- **The order of the hooks.** This hook is attached **before** the reading hooks. PyTorch calls hooks in the order in which they were attached and passes the replaced output to the following ones. The `embed` reading point therefore does see $e(\alpha)$.

This is the **only** modification of the computation in the whole step. It is part of the definition of the method, and we draw no causal conclusion from it.

---

## 7. Conductance

### The idea

Along the path, when α advances by a small step $d\alpha$:

- each internal point X of the computation changes by a small $dX$;
- the metric reacts to this change by approximately $\frac{\partial m}{\partial X} \cdot dX$ (gradient × change, valid for a **small** change).

By adding up these small reactions over the whole path, we obtain the share of $\Delta m$ that "flows" through the change of X. This is the **conductance** of X:

$$C_X = \int_0^1 \frac{\partial m}{\partial X} \cdot \frac{dX}{d\alpha}\, d\alpha.$$

The dot "·" is a dot product: we multiply coordinate by coordinate and add up. This is nothing other than the first order of section 5, but applied to an infinity of very small steps, where it is exact.

Back to $f(x) = x^3$ between 0 and 1: $C = \int_0^1 3x^2\, dx = 1$. We recover exactly the true difference.

### An example with two variables

A metric depends on two internal quantities $h_1$ and $h_2$: $m = h_1^2 + 3 h_2$. Along the path, $h_1 = x$ and $h_2 = 2x$, for $x$ going from 0 (b) to 1 (a).

- The true difference is $\Delta m = (1 + 6) - 0 = 7$.
- The conductance of $h_1$ is $\int_0^1 2h_1\, dh_1 = 1$.
- That of $h_2$ is $\int_0^1 3\, dh_2 = 3 \times 2 = 6$.
- The sum is $1 + 6 = 7 = \Delta m$.

The first order, computed at a, would give $2 \times 1 = 2$ for $h_1$, since the slope of $h_1^2$ at 1 is 2. It would give $3 \times 2 = 6$ for $h_2$, and would be exact for $h_2$ because $m$ is linear in $h_2$. In total, 8 instead of 7: the first order goes wrong where the function is curved.

---

## 8. Completeness and complete cuts

### The property

In the example above, the sum of the conductances gives back exactly Δm. This is no coincidence.

A **complete cut** is a set of quantities through which **all of the computation** that leads to the decision **passes**: the rest of the computation depends only on it. The residual stream at the input of a layer is one, because the next layer receives nothing else.

For a complete cut X, the chain rule gives, at every instant of the path:

$$\frac{dm}{d\alpha} = \sum_p \frac{\partial m}{\partial X_p} \cdot \frac{dX_p}{d\alpha},$$

where $p$ runs over the positions. Integrating from 0 to 1, on the left we get $m(a) - m(b)$, and on the right the sum of the conductances:

$$\sum_p C_X(p) = \Delta m.$$

This is **completeness**. It is exact in theory. In practice, the integral is approximated (section 9), and **the measured deviation from this equality is the integration error**. It is the reliability check of the whole step (criterion 4).

**Which Δm?** The passes of the path are done with the gradient enabled, hence through the attention computation specific to this mode (section 2). Their Δm deviates from that of the reference passes without gradient by at most 7.5e-5, below the 1e-4 threshold. Completeness is checked against the Δm **of the path**: that is the one the integral must recover exactly.

### Which cuts?

In `instrument.py`, `observation_points` (line 246) marks each point with `cut=True` if it is a complete cut. There are 44 of them:

- the embedding;
- the input and the middle of each layer of the trunk;
- the output of the trunk, before and after the final normalization;
- the input, the middle and the output of each layer of the head;
- the markers, the hidden layer of the scorer and the logits.

The output of a mixer (`mixer_out`), on the other hand, **is not** a cut: the residual connection bypasses it ($h + \text{mixer}(h)$), so part of the computation does not go through it.

---

## 9. The trapezoidal rule and the number of steps

### Approximating an integral

We cannot compute the integral exactly: we only know the gradient at the points where we have done a pass. We therefore divide the path into N regular steps, $\alpha_k = k / N$, and approximate the area under the curve with **trapezoids**.

Example: $\int_0^1 3x^2\, dx = 1$.

- **N = 2**: the points are 0, 0.5, 1, and the values 0, 0.75, 3. The area of the two trapezoids is $0.5 \times (0 + 0.75)/2 + 0.5 \times (0.75 + 3)/2 = 1.125$. The error is 0.125.
- **N = 4**: the values are 0, 0.1875, 0.75, 1.6875, 3, and the area is 1.03125. The error is 0.03125.

Doubling N divided the error by 4. That is the rule for a **smooth** curve.

### In the code

At each step $k$, the path pass (`path_pass`, `attribution.py`, line 76) gives, for each point X, its value $X_k$ and the gradient $g_k$. The contribution of the segment between two steps is (line 175):

$$\tfrac{1}{2}(g_{k-1} + g_k) \cdot (X_k - X_{k-1}).$$

This is a trapezoid: the average of the slopes at both ends, multiplied by the change of X over the segment. The function `integrate` (line 156) does $N + 1$ passes and adds up the $N$ segments.

### Adaptive N

We do not know the necessary N in advance. `attribute` (`verify.py`, line 113) therefore starts at N = 128, measures completeness on the 44 cuts, and doubles N as long as the deviation exceeds 1% of |Δm|, up to 2048 at most.

The 1% tolerance was set **before** any result. If it were not met at N = 2048, the criterion would fail, and we would say so. Widening the tolerance to make the check pass would be a short-circuit.

In practice, N = 128 was enough for 13 pairs out of 16. `basket` required N = 1024.

### When the curve has corners

For `basket` and `payment`, doubling N divides the error only by 1.4 to 2.1, instead of 4. One possible explanation, not verified, has to do with the **ReLUs** of the decision head, the function $\max(0, u)$, which has a corner at 0 ([step 1, section 5](../step_1/noob-en.md#5-the-mlp-a-position-by-position-computation)). When a ReLU neuron switches from "off" to "on" along the path, the gradient jumps abruptly. For a curve that jumps, the trapezoidal rule gains only a factor of 2 when N doubles.

---

## 10. Sorting the conductance: by position, by head

### By position

A point such as `trunk.5.mlp_out` has shape `(1, L, 1024)`: a batch dimension of size 1, L positions, 1024 numbers per position. The product "gradient × change" has the same shape. The conductance is the sum of all these products. We can therefore **group** it: by summing only over the 1024 numbers of each position, we get one conductance per position, of shape `(L,)`. The sum of these L numbers gives back the total conductance.

This is what `per_index` does (`attribution.py`, line 57). The **sorting axis** of a point is declared in `observation_points`:

- `position`: one row per position;
- `marker`: one row per marker, for the points at the end of the head;
- `none`: no axis, for the question-type embedding.

### By head

The output of the 16 heads of an attention, `attn.z`, has shape `(1, L, 16 × 64)`: 16 blocks of 64 numbers placed end to end, one per head. By summing over each block, we get one conductance per position and per head, of shape `(L, 16)`. That is `per_head`, line 71.

### Accumulating without losing precision

Each step is computed in float32 on the graphics processor (MPS). The contributions, reduced by position, are then brought back to the CPU in **a single transfer** (`to_cpu`, line 136) and added up in **float64**, double precision ([step 1, section 16](../step_1/noob-en.md#16-floating-point-arithmetic-and-determinism)). The rounding error of the sum, over up to 1024 steps, thus remains negligible compared with the integration error that we measure.

---

## 11. Splitting an attention into heads, exactly

### Why it is possible

After the 16 heads, an **output projection** $W_O$ (a matrix) transforms $z$ into what the layer writes into the stream:

$$\text{out} = z\, W_O^\top.$$

In the trunk, this projection has **no bias**: it is a **linear** map, with no added constant. We can therefore write the output as a sum of contributions, one per head:

$$\text{out} = \sum_h z_h\, W_{O,h}^\top.$$

By the chain rule, the gradient with respect to $z$ is $g_z = g_\text{out}\, W_O$. We deduce that **the sum of the conductances of the heads equals the conductance of the output of the layer**.

### Example

We take 2 heads of dimension 1 and an output of dimension 1, with $W_O = [2, -1]$, so $\text{out} = 2 z_0 - z_1$.

- Gradient of the metric with respect to the output: $g_\text{out} = 3$. So $g_z = 3 \times [2, -1] = [6, -3]$.
- Change along one step: $dz = [0.1,\ 0.2]$.
- Conductance of head 0: $6 \times 0.1 = 0.6$. That of head 1: $-3 \times 0.2 = -0.6$. Their sum is 0.
- Conductance of the output: $3 \times (2 \times 0.1 - 0.2) = 0$. It is the same thing.

Here, the two heads exactly compensate each other: each has a role, but the layer, seen as a block, has none. This is one reason to look at the heads one by one.

### In the decision head

The head uses `MultiheadAttention`, which has a bias $b_O$ and does not expose $z$.

- **The bias** is a constant: it does not change along the path, so it does not contribute to any conductance. The equality still holds.
- **$z$ is recomputed** at each step from the input of the attention (`head_attention_z`, `instrument.py`, line 412), as in step 1 ([section 10](../step_1/noob-en.md#10-fused-kernels-and-recomputed-quantities)). Its gradient is obtained by $g_z = g_\text{out}\, W_O$ (`attribution.py`, line 115).

The check (criterion 5, `head_sums`, `verify.py`, line 135) compares the sum of the 16 heads with the conductance of the layer. The worst deviation is 3.7e-5 × |Δm|, for a tolerance of 1e-3.

---

## 12. Components: what their conductance measures

A **component** is here something that **writes** into the residual stream:

- the output of a mixer: `trunk.{i}.attn` or `trunk.{i}.conv`, read at the point `mixer_out`;
- the output of an MLP: `trunk.{i}.mlp`, at the point `mlp_out`;
- an attention head: `trunk.{i}.attn.h{k}`;
- the attention, the MLP and the heads of the 2 layers of the decision head: `head.{j}.…`.

There are 164 of them: 36 layers and 128 heads. Their list is deduced from the keys present in the results (`components`, `localize.py`, line 82).

### Shares do not add up from one layer to the next

The conductance of a component counts **all** the paths that start from what it writes, including those that go through the following layers. Two components in series therefore see the same difference pass through them.

Two-layer example:

```
h0 = x                      (input, from 0 to 1)
c1 = h0          ; h1 = h0 + c1 = 2x      (component 1 copies its input)
c2 = 3 · h1      ; h2 = h1 + c2 = 8x      (component 2 triples its own)
m  = h2                     so Δm = 8
```

- $C(c_2) = \int 1 \cdot dc_2 = 6$, i.e. 75% of Δm.
- $C(c_1) = \int \frac{\partial m}{\partial c_1} \cdot dc_1 = \int 4\, dx = 4$, i.e. 50%, because $m = 4 h_1$ and $h_1$ contains $c_1$.

The sum is 125%. The path $x \to c_1 \to c_2 \to m$ (which is worth 3) is counted **in both** components. A share of 96% for attention 10 and of 88% for the MLP of the head therefore do not contradict each other: the same difference goes through both.

This is why completeness is checked only on **complete cuts**, and never on a list of components.

---

## 13. The flow map

### The principle

At each complete cut, the conductance per position tells **where** the difference **is** at that stage of the computation. The sum over positions is always Δm (completeness). Only the distribution among positions changes from one cut to the next.

To read this distribution, each position receives a **role**, deduced from the structure of the sequence (`role`, `localize.py`, line 47). The role names are the literal values used in the code and outputs:

- changed tokens (`modifiés`);
- rest of the context (`contexte`);
- question (`question`);
- option text (`options`);
- markers (`marqueurs`);
- delimiters (`délimiteurs`).

The **flow map** gives, cut after cut, the share of Δm carried by each role.

### What preserves it, what moves it

A **position-by-position** operation, such as an MLP or a normalization, does not mix positions. What enters at position $p$ comes out at position $p$. The conductance of each position is therefore the same before and after, exactly in theory.

Here is why. If $y_p = f(x_p)$, then only $y_p$ depends on $x_p$. The gradient at $x_p$ is therefore the slope of $f$ applied to the gradient at $y_p$. The gradient × change product is thus the same on both sides.

Only the **mixers** move the difference:

- a **convolution** from one position to its immediate neighbors;
- an **attention** from any position to any other.

Example with three positions, where an attention copies position 1 to position 3:

| Cut | position 1 | position 2 | position 3 |
|---|---|---|---|
| before the attention | 100% | 0% | 0% |
| after the attention | 40% | 0% | 60% |
| after the following MLP | 40% | 0% | 60% (preserved) |

`conservation` (`verify.py`, line 149) measures this deviation between cuts separated only by position-by-position operations. It is at most 5.2e-3 × |Δm|, of the same order as the integration error, of which it is another measure.

### The dominant position

A role groups several positions. To know which one carries most of it, `analyse` (`localize.py`, line 157) keeps at each cut the **dominant position**, the one with the largest |conductance|. It is this position that reveals, in the README, that attention 8 writes the difference on the word of the question that corresponds to the changed fact, for example `coffee` in "Did Anna order coffee?".

### How to read the median map in the README

Each cell is the **median** over the 16 pairs of the share carried by a role at a cut. The median is the middle value once the numbers are sorted. It is robust to extreme values: for [1, 2, 3, 100], the mean is 26.5 and the median 2.5. The pairs with small |Δm| produce precisely extreme shares, up to 1964%.

A row in bold follows an attention layer. One sees the difference leave the changed tokens, move to the question, then to the markers.

---

## 14. Reading the metric across the layers

### The principle

The decision head expects the output of the trunk, after its final normalization (`embedding_norm`). We can instead give it **the state of the residual stream of an intermediate layer**, normalized in the same way, and look at the decision it draws from it. We obtain the decision the model would make if the trunk stopped there.

This is `metric_lens` (`attribution.py`, line 220). It applies the model's own modules (`embedding_norm`, then `decide`, `instrument.py`, line 196) to states already read during a normal pass. The model's computation is not modified.

At the output of the trunk, this is exactly the model's computation: the reading must give back the reference metric bit for bit (criterion 6).

### What it says, and what it does not say

The head was trained only on complete trunk outputs. At intermediate layers, it reads states it has never seen. A weak reading therefore does not mean that the information is absent: it may be present in a form that the head cannot read yet.

This is what the README observes. After attention 10, the markers already carry 28% to 77% of Δm according to the flow map. Yet the head reads only 0% to 20% of it. The difference has arrived, but it has not yet been "put into shape".

---

## 15. Candidates, stable components

### The rule, set in advance

A component is a **candidate** for a pair if its conductance reaches 10% of |Δm| in absolute value (`CANDIDATE_SHARE`, `localize.py`, line 32). The rule was written in the plan before any result. We do not adjust it after the fact to obtain a shorter list: that would be choosing the conclusion before measuring it.

### Why it selects poorly

According to section 12, the same difference goes through many components in series, and each of them then has a high conductance. The rule thus retains 24 to 36 layers out of 36. This is a **result** of the step, recorded in the README, not a bug to fix.

### Stable components

To see clearly nonetheless, the synthesis (`synthesis`, `localize.py`) reports for each component:

- in how many pairs it is a candidate;
- its **median** share;
- whether it keeps **the same sign** in all pairs, that is, whether it always pushes in the direction of Δm, or always against it.

A component that is a candidate everywhere and has the same sign everywhere is a good suspect for step 3. Attention 10 is the example: it carries at least 86% of Δm in the 16 pairs.

---

## 16. Comparing the first order with conductance

The first order (section 5) costs only one pass, whereas conductance costs N + 1. If it gave the same candidates, it would be enough. `first_order_check` (`localize.py`, line 130) measures this in three ways, and `integrate` computes it at line 183 of `attribution.py`.

**Sign agreement.** This is the share of components where first order and conductance have the same sign. It is counted only where the conductance exceeds 1e-4, the significance threshold. Below that, the sign is only noise.

**Spearman's rank correlation.** We replace each value with its **rank** (0 for the smallest, 1 for the next, etc.), then measure whether the two rankings rise together. It is 1 if the rankings are identical, 0 if they are unrelated, and −1 if they are reversed.

Example on 4 components:

| | c₁ | c₂ | c₃ | c₄ |
|---|---|---|---|---|
| Conductance | 5 | 1 | 3 | 2 |
| Rank | 3 | 0 | 2 | 1 |
| First order | 0.9 | 0.2 | 0.1 | 0.4 |
| Rank | 3 | 1 | 0 | 2 |

The ranks partly agree (c₁ is first on both sides), and the correlation is 0.4. The functions `ranks` and `spearman` (lines 107 and 122) compute it. Ties receive their average rank.

**Candidate recall, and its baseline.** If there are K candidates, we take the K components with the largest |first order| and count how many are candidates.

This number means nothing on its own. If 28 components out of 36 are candidates, a **random** draw of 28 components already contains 28 / 36 ≈ 78% of them on average. The README therefore reports both.

At the level of layers, the first order does no better than chance. At the level of heads, it does better, without being reliable.

**The sum over a cut.** Summed over a complete cut, the first order gives the linear approximation of Δm made from that state. It would be 100% if the model were linear downstream of the cut. It gets close to that at the markers, near the output, and moves far from it at the embedding, where the whole model is linearized.

---

## 17. The files produced and how to read them

| File | Content |
|---|---|
| `outputs/attributions/<id>.json` | Everything about a pair: alignment, position annotations, metrics, metric reading, history of N, checks, conductance and first order of each point, by position (and by head). |
| `outputs/verify_report.json` | The same content without the per-position arrays, plus the criteria. |
| `outputs/localization.md` | The synthesis across pairs, then one section per pair: flow map, dominant position, metric reading, rankings, candidates, first order. |
| `outputs/hypotheses.json` | For each pair, the candidates with their share and the role where they write, the landmarks of the flow map, the dominant positions, and the synthesis. It is the input of step 3. |

To read a pair section in `localization.md`:

- **a row of the flow map**, for example `trunk.11.resid_pre | -2 % | -1 % | +4 % | +30 % | +53 % | +16 %` for `sky`, reads as follows: at the input of layer 11, 53% of the difference is carried by the markers, 30% by the option text and 16% by the delimiters;
- **a ranking row**, for example `trunk.10.attn | +97 % | +23 % | marqueurs | +54 %`, reads as follows: attention 10 carries 97% of Δm in conductance, versus 23% at first order, and it writes mostly at the markers, which receive 54% of Δm from it.

---

## 18. The files of the step

| File | What to look at |
|---|---|
| `cases.py` | The 16 pairs, plain data. |
| `instrument.py` | `encode` and `annotate` (serialization, roles), `forward` and `decide` (differentiable entry point, line 172 and line 196), `observation_points` (line 246, with `axis`, `cut`, `batch`), `head_attention_z` (line 412). |
| `attribution.py` | `path_pass` (line 76, the interpolation hook), `integrate` (line 156, the trapezoids), `per_index` and `per_head` (sorting), `metric_lens` (line 220). |
| `verify.py` | The tolerances at the top of the file (lines 44 to 61), `alignment`, `side_checks`, `attribute` (adaptive N), `head_sums`, `conservation`, then the criteria in `main`. |
| `localize.py` | `role`, `components`, `analyse` (flow map, dominant positions, candidates, first order), `synthesis`. |

---

## Glossary

- **Alignment** — Property of a pair whose two inputs have the same length, the same markers and the same structure, and differ only by ordinary tokens.
- **Analysis threshold** — |Δm| ≥ 0.01: below it, 1% of Δm would fall under the numerical noise, and the pair is not analyzed.
- **Attribution** — Splitting of an observed effect among the components, without modifying anything. Opposed to intervention.
- **Candidate** — Component whose conductance reaches 10% of |Δm| for a pair.
- **Changed positions** — Positions where the tokens of a and b differ, computed by comparison.
- **Complete cut** — Set of quantities through which all of the computation leading to the decision passes.
- **Completeness** — Equality between the sum of the conductances of a complete cut and Δm. The measured deviation is the integration error.
- **Component** — What writes into the residual stream: output of a mixer, of an MLP, or of an attention head.
- **Conductance** — $C_X = \int_0^1 \frac{\partial m}{\partial X} \cdot \frac{dX}{d\alpha}\, d\alpha$: share of Δm that flows through the change of X along the path.
- **Conservation** — Equality, in theory, of the conductance of each position before and after a position-by-position operation.
- **Counterfactual** — Version of an input in which a single detail has been changed.
- **Counterfactual pair** — An input a (human answer *yes*) and an input b (answer *no*) that differ only by one or two tokens.
- **Δm** — $m(a) - m(b)$, the difference in decision metric between the two inputs of a pair.
- **Dominant position** — Position with the largest |conductance| at a cut.
- **First-order approximation** — $g(a) \cdot (X(a) - X(b))$: we act as if the metric varied in a straight line between b and a.
- **float64** — Double-precision floating-point numbers, used to accumulate the conductances.
- **Flow map** — Share of Δm carried by each position role, at each complete cut.
- **Intervention** — Deliberate modification of the computation in order to observe the consequence (step 3).
- **Inversion** — Change of sign of the metric between a and b: the model's decision changes.
- **Leaf (of the graph)** — Tensor from which autograd can differentiate; `requires_grad_(True)` makes a tensor one.
- **Median** — Middle value of a sorted list; not very sensitive to extreme values.
- **Metric reading across the layers** — Decision obtained by applying the final normalization and the head to the state of an intermediate layer.
- **N** — Number of steps of the path.
- **Non-intrusion** — Guarantee that reading does not change the computation: (a) the API alone and (c) the entry point without gradient give bit-identical probabilities.
- **Output projection ($W_O$)** — Matrix that transforms the output of the heads into what the attention writes into the stream.
- **Random draw (baseline recall)** — Average recall obtained by choosing K components at random: K divided by the number of components.
- **Recall** — Share of the candidates found among the components with the largest |first order|.
- **Role of a position** — Changed tokens, context, question, options, markers or delimiters, deduced from the structure of the sequence.
- **Share of Δm** — Conductance divided by Δm, as a percentage. A negative share opposes the difference.
- **Sorting axis** — Dimension along which the conductance of a point is grouped: positions, markers, or none.
- **Spearman (rank correlation)** — Correlation between the ranks of two lists of values; 1 if the rankings are identical.
- **Stable component** — Component that is a candidate in (almost) all pairs and has the same sign in all of them.
- **Trapezoidal rule** — Approximation of an integral by a sum of areas of trapezoids between regular points.
