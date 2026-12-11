# Step 1 — The concepts explained

*English translation of [noob-fr.md](noob-fr.md). The French version is the reference.*

This document is written for an engineer who is new to neural networks. It explains, in order, everything you need to know to understand the code of step 1 and its [README.md](README.md).

It assumes you have read the [noob-en.md of step 0](../step_0/noob-en.md). That document explains what a tensor, its shape, a token, an embedding, a forward pass, a logit, the softmax, the temperature and the metric $z_\text{true} - z_\text{false}$ are. These notions are recalled in one sentence when they come up again here.

A glossary is provided at the end.

---

## 1. What step 1 does, in one sentence

We open up the model to **read all of its intermediate computations** while it makes its decision. We also measure **how much the decision depends on each of them**: this is the gradient. Finally, we **prove that this observation does not change the decision**.

We do not interpret anything yet: we build the measuring instrument, and we check that it is reliable.

---

## 2. The computation of d1 seen from the inside

In step 0, the model was a black box: text went in, two probabilities came out. Here is the inside. Tensor shapes are given for a sequence of $L$ tokens (36 for "The sky is blue.").

```
ids (L,)
  │  embedding: each id becomes a vector of 1024 numbers
  ▼
(1, L, 1024)  ← the "1" is the batch dimension: a single sequence at a time
  │
  │  TRUNK: 16 layers. Each one reads the residual stream and adds two contributions to it:
  │    1. a "mixer" (short convolution or attention), which mixes positions with each other
  │    2. an MLP, which transforms each position separately
  ▼
(1, L, 1024)
  │  final normalization
  │
  │  DECISION HEAD: + embedding of the question type, then 2 transformer layers
  ▼
(1, L, 1024)
  │  we keep only the 2 <mask> positions (one per option)
  ▼
(1, 2, 1024)
  │  scorer: a small network that turns each vector into a single number
  ▼
2 logits [z_false, z_true]  →  metric z_true − z_false  →  P(yes) = sigmoid(metric / T)
```

The **batch dimension** generally makes it possible to process several sequences at the same time. Here, we always process a single one, hence the `1` at the start of the shapes.

Sections 3 to 8 describe each building block. Sections 9 onward describe how we observe them.

---

## 3. The residual stream: the shared whiteboard

This is the most important concept for reading the model.

At each position of the sequence, there is a vector of 1024 numbers. Taken together, these vectors form the **residual stream**. Each layer **reads** this stream, computes something, then **adds** its result to the stream, instead of replacing it:

```
h = h + mixer(norm(h))     # the mixer writes its contribution
h = h + mlp(norm(h))       # the MLP writes its own
```

A useful analogy: the residual stream is a **whiteboard**. Each layer reads what is written on it, then adds its own notes without erasing anything. At the end, the decision head reads the whiteboard.

Example with vectors of 2 numbers instead of 1024:

| | value |
|---|---|
| stream before the layer | $[1.0,\ 2.0]$ |
| contribution of the mixer | $[0.5,\ -1.0]$ |
| stream after the mixer | $[1.5,\ 1.0]$ |
| contribution of the MLP | $[-0.2,\ 0.3]$ |
| stream after the layer | $[1.3,\ 1.3]$ |

In the code, these states are named `resid_pre` (before the layer), `resid_mid` (after the mixer) and `resid_post` (after the MLP). The contributions are named `mixer_out` and `mlp_out`. The coherence check `resid_pre + mixer_out = resid_mid` (in `verify.py`, function `coherence`, line 132) checks exactly the addition in the table above.

---

## 4. Normalization

Before reading the stream, each block **normalizes** it: it brings each vector back to a standard size, so that computations stay within a stable range of values.

The trunk uses **RMSNorm**. Each vector is divided by the square root of the mean of its squares, then multiplied by learned weights $w$:

$$\text{RMSNorm}(x) = \frac{x}{\sqrt{\text{mean}(x^2) + \varepsilon}} \cdot w$$

Example with $x = [3, 4]$ and $w = [1, 1]$: the mean of the squares is $(9 + 16) / 2 = 12.5$, its square root is $3.536$, and the result is $[0.849,\ 1.131]$.

The head uses **LayerNorm**, which first subtracts the mean of the vector. The idea is the same.

An important point for observation: normalization **does not modify the stream**. It makes a normalized copy of it for the block that follows. This is why we read the residual stream **at the input** of the normalizations (`operator_norm`, `ffn_norm`).

---

## 5. The MLP: a position-by-position computation

The **MLP** (*multi-layer perceptron*) transforms the vector at each position **independently of the other positions**. It first enlarges the vector (from 1024 to 4608 numbers in the trunk), applies a nonlinear function to it, then reduces it back to 1024 numbers.

The 4608 intermediate values are often called **neurons**. We read them at the point `mlp.hidden`.

The trunk uses a variant called **SwiGLU**:

$$\text{MLP}(x) = W_2\big(\text{SiLU}(W_1 x) \odot W_3 x\big)$$

- $W_1$, $W_2$ and $W_3$ are weight matrices.
- $\odot$ is the element-wise product.
- $\text{SiLU}(u) = u \cdot \sigma(u)$, where $\sigma$ is the sigmoid. It is a **smooth** curve: it has no kink.

The head uses a classic MLP with **ReLU**, defined as $\text{ReLU}(u) = \max(0, u)$. This curve has a **kink** at $u = 0$: its slope jumps abruptly from 0 to 1. This detail matters for finite differences (section 14).

---

## 6. The short convolution: each position only sees its neighbors

Ten of the sixteen trunk layers use a **short convolution** (`ShortConv`) as their mixer. It is the simplest way to mix positions with each other.

1. A projection (`in_proj`) produces three vectors of 1024 numbers at each position: $B$, $C$ and $x$. We read them together at the point `conv.bcx`.
2. At each position $p$, we combine $B \cdot x$ from three positions: the previous one, $p$ itself and the next one, with three learned weights $w_0$, $w_1$ and $w_2$ per channel:
   $$y_p = w_0 (Bx)_{p-1} + w_1 (Bx)_p + w_2 (Bx)_{p+1}$$
3. We multiply by $C$, then an output projection (`out_proj`) writes the result into the stream. We read $C \cdot y$ at the point `conv.out_pre`.

A convolution layer therefore propagates information **only from a position to its neighbors**. This is exactly what the raw divergence view shows (`outputs/divergence.md`). Changing "blue" into "green" at first only modifies the neighboring positions. The question, further along in the sequence, is only affected after the first **attention** layer.

---

## 7. Attention: each position can read all the others

Six trunk layers (2, 5, 8, 10, 12, 14) and both head layers use **attention** as their mixer. It is the mechanism that allows a position to retrieve information from anywhere in the sequence.

### The principle

Each position produces three vectors:

- a **query** $q$: what I am looking for;
- a **key** $k$: what I contain;
- a **value** $v$: what I pass on if I am chosen.

For a given position, we compare its query to the keys of all positions with a dot product. We turn these **scores** into positive weights summing to 1 with a softmax. These are the **attention weights**. Finally, we take the average of the values, weighted by these weights.

### Example with 3 positions

Suppose the query of position 1 gets the scores $[2, 1, 0]$ against the keys of positions 1, 2 and 3.

- The softmax gives $[e^2, e^1, e^0] / (e^2 + e^1 + e^0) = [0.665,\ 0.245,\ 0.090]$.
- With the values $v_1 = [1, 0]$, $v_2 = [0, 1]$ and $v_3 = [1, 1]$, the output is:
  $$0.665 \cdot [1, 0] + 0.245 \cdot [0, 1] + 0.090 \cdot [1, 1] = [0.755,\ 0.335]$$

Position 1 therefore mostly read its own value, a little of position 2's and very little of position 3's.

The table of all these weights, for all pairs of positions, forms an $L \times L$ matrix called the **attention pattern**. We store it at the point `attn.pattern`.

### The refinements used by d1

- **Several heads.** This computation is done 16 times in parallel, with different projections. Each head works on vectors of 64 numbers. The 16 outputs are concatenated ($16 \times 64 = 1024$), which gives the point `attn.z`. An output projection then writes the result into the stream.
- **GQA** (*grouped-query attention*). In the trunk, there are 16 query heads but only 8 key and value heads: each pair of query heads shares the same keys and values. This is why `attn.k` has the shape `(1, L, 8, 64)` whereas `attn.q` has the shape `(1, L, 16, 64)`.
- **RoPE** (*rotary position embedding*). Before the dot product, $q$ and $k$ are "rotated" by an angle that depends on their position. The score thus depends on the distance between the two positions, and the model knows who is near whom.
- **Normalization of q and k.** It is done before RoPE, hence the points `attn.q` and `attn.k`, read at the output of `q_layernorm` and `k_layernorm`.
- **Bidirectional.** Each position can read all the others, before as well as after it (see step 0, section 10). No mask prevents looking at "the future".

---

## 8. The decision head

The head takes the stream at the output of the trunk and proceeds in four stages:

1. it adds to every position a learned vector that depends on the **question type** (yes/no, choice, rating): this is the point `head.type_emb`;
2. it applies **two classic transformer layers** (PyTorch's `nn.TransformerEncoderLayer`). Each one consists of a 16-head attention, then a ReLU MLP, each preceded by a LayerNorm and wrapped in a residual connection;
3. it **extracts** the vectors at the positions of the two `<mask>` markers: this is the point `head.markers`;
4. it passes each of these vectors through the **scorer** (LayerNorm, linear layer, GELU, linear layer), which returns one logit per option: this is the point `head.logits`.

---

## 9. Hooks: placing sensors without touching the engine

A PyTorch network is made of **modules** (`nn.Module`): a linear layer, a normalization, an attention, a whole layer, etc. PyTorch lets you attach to any module a function that is called automatically every time the computation passes through that module. This function is called a **hook**. There are two kinds:

- a **forward pre-hook**, called just **before** the module, with its inputs;
- a **forward hook**, called just **after** the module, with its inputs and its output.

A hook can **read** the values and store them somewhere. It can also **return** a new value, which then replaces the module's input or output.

Our reading hooks return **nothing** (`None`), so they replace nothing. They are defined in `instrument.py`, function `_reader` (line 360), and attached by `attach_readers` (line 386).

```python
# Hook de lecture : range la sortie du module dans `store`, sans la modifier.
def post_hook(module, args, output):
    store[name] = output      # pas de "return" : la sortie continue telle quelle
```

**Why read some states at the input of the next module?** The residual stream states (`resid_pre`, `resid_mid`) are produced by an addition (`h = h + x`) written directly in the trunk's loop. It is not a module, so no hook can be attached to it. We therefore read these states at the moment they **enter** the next module, the normalization (section 4).

The complete list of the 145 read points is **generated** from the structure of the loaded model (`observation_points`, line 252) and documented in `outputs/catalogue.md`.

Only one type of hook **modifies** the computation: the one that adds a perturbation, in `verify.py` (`attach_perturbation`, line 200). It is only used to check gradients (sections 14 and 15) and is never active during a capture.

---

## 10. Fused kernels and recomputed quantities

A **kernel** is the routine that executes an operation on the processor: a matrix product, a softmax, etc.

To go faster, libraries use **fused kernels**, which chain several operations into a single routine. Attention is the typical example. The function `scaled_dot_product_attention` computes the scores, the softmax and the weighted average in one go, **without ever storing the attention pattern** in memory.

The pattern therefore exists nowhere, and it cannot be read with a hook. We **recompute** it from what we have read ($q$ and $k$, plus RoPE). This is the function `recompute` (`instrument.py`, line 504). Then we **check** that this recomputation is correct: the recomputed pattern, applied to the read values, must give back the actual output of the heads (`attn.z`). The measured deviation is at most $1.0 \times 10^{-6}$ in relative terms.

---

## 11. Annotating positions

For a measurement to be readable, you need to know what each position corresponds to: is it a word of the context, a word of the question, or a marker?

The sequence always follows the same format, defined by the model's code:

```
<bos> <state> context <q> question (<opt> <mask> option text </opt>)+ <decide>
```

The function `annotate` (`instrument.py`, line 135) walks through the sequence and assigns a **segment** to each position. Each delimiter opens a new segment: `bos`, `state`, `question`, `option` or `decide`. It also indicates which option is concerned and marks the `<mask>` positions.

It depends **only on the structure** of the sequence, never on its content. It therefore works for any question, as required by the rule "nothing specific to one example".

---

## 12. The gradient: the sensitivity of the decision

### The idea

The **gradient** of an output with respect to an intermediate quantity answers a precise question: *if I change this quantity very slightly, by how much does the output change?*

Example with a function of two variables, $f(x_1, x_2) = 3x_1 - 2x_2 + x_1 x_2$, at the point $(1, 2)$:

- $f(1, 2) = 3 - 4 + 2 = 1$;
- the **partial derivative** with respect to $x_1$ is $\partial f / \partial x_1 = 3 + x_2 = 5$;
- the partial derivative with respect to $x_2$ is $\partial f / \partial x_2 = -2 + x_1 = -1$;
- the **gradient** is the vector of partial derivatives: $[5, -1]$.

We can check this by increasing $x_1$ by $0.01$: $f(1.01, 2) = 3.03 - 4 + 2.02 = 1.05$. The output has indeed increased by $0.05 = 5 \times 0.01$.

### In our case

The output is the **decision metric** $z_\text{true} - z_\text{false}$ (see step 0, section 12): positive for *yes*, negative for *no*. For each read point, for example `trunk.5.mlp_out` of shape `(1, L, 1024)`, the gradient has **the same shape** as the point. Each of its numbers says how much the metric would react to a small change in the corresponding value.

### What the gradient says, and what it does not say

The gradient is **local** information: it describes the slope at the exact point where we are. If the function is curved, or has kinks like ReLU, a larger change can have a very different effect from what the slope predicts. This is why the gradient alone proves no causality. The interventions of the following steps will be necessary.

---

## 13. Autograd: how PyTorch computes gradients

Computing by hand the derivatives of a network with 600 million parameters is impossible. PyTorch does it automatically: this is **autograd**.

1. **During the forward pass**, if gradient mode is active, PyTorch records each operation performed and what it depends on. This gives a **computation graph**.
2. **During the backward pass**, PyTorch walks through this graph in reverse, from the output to the inputs. It applies the **chain rule**: if $m = g(h)$ and $h = f(x)$, then $\partial m / \partial x = (\partial m / \partial h) \cdot (\partial h / \partial x)$.

Three details of the code relate to this:

- **`torch.no_grad()`** disables the recording of the graph. It is faster, and it is the mode of the model's public API.
- **`torch.autograd.grad(métrique, [tenseurs])`** (that is, `(metric, [tensors])`) returns the gradient of the metric with respect to each tensor in the list, in a single backward pass. It is called in `run`, at line 466 of `instrument.py`.
- **`.tolist()`** converts a tensor into a Python list. The public API does this on the probabilities, which **cuts the graph**, and no gradient is then possible. This is why the step builds its own **differentiable entry point** (`forward`, line 187). It is a faithful copy of the model's assembly, but it stops at the logits, without conversion to a list.

---

## 14. Finite differences: checking a gradient "by hand"

### The formula

To check a derivative without autograd, we do what we did in section 12: we change the input a little and look at how much the output changes. The most accurate version is the **centered finite difference**:

$$f'(x) \approx \frac{f(x + s) - f(x - s)}{2s}$$

Example with $f(x) = x^3$ at $x = 1$, whose exact derivative is 3:

| step $s$ | estimate | error |
|---|---|---|
| 0.1 | $(1.331 - 0.729) / 0.2 = 3.01$ | 0.01 |
| 0.01 | $(1.030301 - 0.970299) / 0.02 = 3.0001$ | 0.0001 |

The error is divided by 100 when the step is divided by 10: it is proportional to $s^2$. It is called the **truncation error**, and it comes from the curvature of the function.

### The step-size dilemma

On a computer, shrinking the step does not work indefinitely. With a tiny step, $f(x + s)$ and $f(x - s)$ are almost equal, and their difference is drowned in rounding errors (section 16). We therefore have two errors that vary in opposite directions:

```
error
  │\                         /
  │ \  rounding         curvature
  │  \                     /
  │   \___             ___/
  │       \___________/
  └──────────────────────────── step size
         too small   good   too large
```

The study `fd_study.py` measures this curve on all cases and all points. The best step is the one that changes the metric by about 0.01 (see the README).

### In a space with thousands of dimensions

A point such as `trunk.5.mlp_out` contains $L \times 1024$ numbers. We do not check each number separately. We check the **derivative in one direction**: the direction $u$ of the gradient itself, scaled to length 1. In this direction, the expected derivative is exactly the **norm** of the gradient (its length $\|g\|$). If the computed gradient were wrong (wrong tensor, wrong sign, wrong scale), the finite difference would not recover this norm.

### Richardson extrapolation

Since the truncation error is approximately $a \cdot s^2$, it can be eliminated by combining two steps:

$$\frac{4 \cdot D(s/2) - D(s)}{3}$$

where $D(s)$ is the finite difference with step $s$. The $s^2$ term cancels out. On this model, Richardson with step 0.1 does better than the centered difference with the same step (62.8% of points below $10^{-3}$, versus 42.6%), but worse than the centered difference with step 0.01 (78.8%). The error therefore does not reduce to the $s^2$ term alone (see the README).

### The limits encountered

The worst-verified point is `head.1.attn_in`, the input of the attention of the last head layer. It is the worst point at every step size, except the smallest, where rounding dominates everywhere (`outputs/fd_study.md`). Its gradient is among the smallest in the catalogue: 20 to 500 times smaller than the median, depending on the case. Yet the step is chosen so that the metric changes by a fixed amount. The smaller the gradient, the further one has to move, and the more the curvature of the function comes into play.

A small gradient is not enough to explain it, however: `head.1.mlp_out` has an even smaller gradient and checks out well. One difference between the two: the path starting from `head.1.attn_in` goes through the attention softmax and the head's ReLU (section 5), which has a kink; the path starting from `head.1.mlp_out` goes through neither. This is a hypothesis, not an established result.

This is not a defect of the gradient, whose plumbing is checked exactly (section 15), but a limit of the verification method. It is also a warning for what follows: at these places, the slope does not predict well the effect of a change of realistic size.

---

## 15. The exact plumbing check

Finite differences check two things at once:

- that **autograd** computes correctly, which is PyTorch's job, tested by millions of users;
- that **our plumbing** is correct: the tensor whose gradient we report is indeed the one flowing through the computation.

The second point is our real responsibility. We check it **exactly**, with no rounding and no step, using a trick (`gradient_plumbing`, `verify.py`, line 236):

1. we add to the point a tensor $\delta$ **filled with zeros** but declared differentiable (`torch.zeros_like(x, requires_grad=True)`, line 251);
2. since $\delta = 0$, the forward pass gives exactly the same values;
3. the gradient of the metric with respect to $\delta$ is, by definition, the gradient with respect to the point;
4. it must therefore be **bit-identical** to the gradient read by our hooks.

It is, for the 145 points of the 8 cases, that is 1160 comparisons out of 1160.

---

## 16. Floating-point arithmetic and determinism

### float32 computations are not exact

A float32 number has only about 7 significant digits (see step 0, section 4). Each operation rounds its result. A surprising consequence: **the order of operations changes the result**. In float32:

- $(10^8 + 1) - 10^8 = 0$, because $10^8 + 1$ rounds to $10^8$;
- $(10^8 - 10^8) + 1 = 1$.

A matrix product performs thousands of additions. Depending on the kernel used, it does not perform them in the same order, and the last digits of the result differ.

### Determinism and bit-identity

- A computation is **deterministic** if, rerun identically (same input, same kernel, same device), it gives exactly the same result. We checked this: 5 identical runs per case, on MPS as well as on CPU.
- Two results are **bit-identical** if all their numbers are exactly equal, down to the last bit. We test this with `torch.equal`. A simple addition redone with the same operands always gives the same bit-identical result, which is why some coherence checks have a **zero tolerance**.
- A recomputation through a different path (section 10) cannot be bit-identical. We then measure the **relative deviation**: the maximum deviation divided by the largest reference value. We compare it to a tolerance ($10^{-5}$, about 80 times the relative precision of float32, $1.19 \times 10^{-7}$).

---

## 17. When PyTorch changes computation path without warning

PyTorch chooses by itself which kernel to use, depending on the circumstances. The step brought two cases of this to light:

- **On CPU, the head's fast path.** `nn.TransformerEncoderLayer` has a very fast fused kernel (the *fast path*). PyTorch only uses it if no hook is attached to the layer and gradient mode is inactive. Attaching a simple reading hook therefore switches the layer to the normal path, and the last digits of P(yes) change (by at most $6 \times 10^{-8}$). This is why the CPU is not the reference device.
- **On MPS, attention in gradient mode.** We compare, point by point, the activations of the pass with gradient to those of the pass without gradient, in the order of the computation. In all 8 cases, the first point that differs is `trunk.2.attn.z`, the output of the heads of the first attention layer, while $q$, $k$ and $v$ are still identical. It is therefore the attention computation itself (`scaled_dot_product_attention`) that changes when gradient is active. The most likely explanation is that PyTorch chooses a different kernel, able to prepare the backward pass; its code was not inspected. The deviation then propagates to everything that follows, and reaches at most $2 \times 10^{-5}$ on the metric. On CPU, the two passes are bit-identical.

Hence the organization of `run` (`instrument.py`, line 409):

- a **pass without gradient**, bit-identical to the public API, provides the outputs and the activations;
- a **second pass, with gradient**, is used only for the gradients. Its deviation from the first is measured and reported.

---

## 18. Numerical noise

The same model, with the same weights and the same input, gives on MPS and on CPU metrics that differ by at most $5.1 \times 10^{-5}$. Both computations are legitimate: the difference comes solely from the order of operations in the kernels.

This deviation is a good measure of **numerical noise**. In the following steps, an effect on the metric smaller than this noise cannot be distinguished from mere rounding. It therefore cannot be considered real.

---

## 19. Storing captures

A capture is written to two files:

- a **safetensors** file contains the tensors: activations and gradients. It is a simple format, which stores only numbers, with their name and shape. Unlike Python's `pickle` format, it cannot execute code when opened. It can be read back without the model;
- a **JSON** file contains the context: the case, the environment, the annotated tokens, the probabilities and the metric.

A complete capture weighs about 1.8 MB per token. The attention pattern, of size $L \times L$, grows faster than the rest as the sequence gets longer.

---

## 20. Reading the raw divergence view

`compare_pairs.py` compares two cases that differ by only one detail ("blue" and "green", for example). For each residual stream state and each position $p$, it computes the **relative deviation** between the two vectors:

$$\frac{\|a_p - b_p\|}{\|a_p\|}$$

where $\|\cdot\|$ is the length of the vector. It is 0 if the two cases are identical at this position, and about 1 if the vector has changed as much as its own size.

The resulting table (`outputs/divergence.md`) shows **when** and **where** the difference propagates. It tells in which layers it reaches the question, then the markers. It does **not** tell **why**, and proves nothing causal: it is a starting point for formulating hypotheses in step 2.

---

## 21. The files of the step

| File | Role | Concepts |
|---|---|---|
| `cases.py` | The working cases and the pairs, as data | 11 |
| `instrument.py` | Loading, differentiable entry point, observation points, hooks, recomputations, annotations, storage | 2 to 13, 17, 19 |
| `catalogue.py` | Generates `outputs/catalogue.md` | 9 |
| `capture.py` | Capture, saving, reloading and costs | 19 |
| `verify.py` | All the checks; fails if a criterion is not met | 3, 10, 14 to 18 |
| `fd_study.py` | Study of finite-difference step sizes | 14 |
| `compare_pairs.py` | Raw view of divergences between pairs | 20 |

---

## Glossary

| Term | Definition |
|---|---|
| **Annotation** | Role of each position (segment, option, marker), deduced from the structure of the sequence. |
| **Attention** | Mixer that lets each position read all the others, through a weighted average of their values. |
| **Attention head** | One of the 16 attention computations carried out in parallel in a layer. |
| **Attention pattern** | $L \times L$ matrix of the attention weights of one head. |
| **Autograd** | PyTorch mechanism that automatically computes gradients from the computation graph. |
| **Backward pass** | Walk through the computation graph in reverse to compute the gradients. |
| **Batch dimension** | First dimension of a tensor, which makes it possible to process several sequences at once (here only one). |
| **Bit-identical** | All numbers are exactly equal, down to the last bit. |
| **Centered finite difference** | Estimate of a derivative by $(f(x+s) - f(x-s)) / 2s$. |
| **Computation graph** | Record of the operations of the forward pass, used by autograd. |
| **Deterministic** | Gives exactly the same result when rerun identically. |
| **Differentiable entry point** | Our copy of the model's assembly, which keeps the computation graph up to the logits. |
| **Fast path** | Fused kernel that PyTorch uses for some layers when nothing prevents it (hook, gradient). |
| **GQA** | Attention in which several query heads share the same keys and values. |
| **Gradient** | Vector of partial derivatives: sensitivity of the output to each value of a tensor. |
| **Hook** | Function attached to a PyTorch module, called before (*pre-hook*) or after (*hook*) its execution. |
| **Kernel** / **fused kernel** | Routine that executes an operation on the processor; version that chains several of them without storing the intermediates. |
| **Key, query, value** | The three vectors that each position produces for attention. |
| **LayerNorm / RMSNorm** | Normalizations that bring each vector back to a standard size. |
| **Mixer** | Block of a layer that mixes positions with each other: short convolution or attention. |
| **MLP** | Block that transforms each position independently, going through a larger dimension. |
| **Module** | Building block of a PyTorch network (`nn.Module`), to which hooks can be attached. |
| **Neuron** | One of the intermediate values of an MLP (point `mlp.hidden`). |
| **Numerical noise** | Variation of a result due solely to rounding and to the order of operations. |
| **Observation point** | An intermediate tensor read by a hook, identified by a stable name. |
| **Plumbing check** | Exact verification that the read gradient indeed corresponds to the tensor flowing through the computation. |
| **Relative deviation** | Maximum deviation divided by the largest reference value. |
| **ReLU, SiLU, GELU** | Nonlinear functions; ReLU has a kink at 0, SiLU and GELU are smooth. |
| **Residual stream** | The vectors of all positions, which each layer reads and adds to. |
| **Richardson extrapolation** | Combination of two finite differences that eliminates the $s^2$ error. |
| **RoPE** | Rotation of $q$ and $k$ according to their position, which makes attention sensitive to distances. |
| **safetensors** | File format that stores only tensors, safe and readable without the model. |
| **Short convolution** | Mixer that combines each position with its two immediate neighbors. |
| **Tolerance** | Maximum deviation accepted for a check to be considered met. |
| **Truncation error** | Error of a finite difference due to the curvature of the function; proportional to $s^2$. |
