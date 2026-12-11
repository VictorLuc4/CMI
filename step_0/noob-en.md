# Step 0 — The concepts explained

*English translation of [noob-fr.md](noob-fr.md). The French version is the reference.*

This document is aimed at an engineer who has never worked with neural networks. It explains, in order, everything you need to know to understand [main.py](main.py) and [README.md](README.md).

No concept is used before it has been explained. A glossary is provided at the end.

---

## 1. What step 0 does, in one sentence

We download a decision model, give it a short text (the *context*) and a closed question, and read its answer: a probability for *yes* and a probability for *no*.

---

## 2. A neural network is a function with many parameters

An ordinary function, for example $y = 2x + 1$, has two fixed numbers: 2 and 1. These are its **parameters**.

A neural network is a function of the same kind, only much larger:

- it takes numbers as input and returns numbers as output;
- in between, it chains simple operations: multiplications, additions and a few non-linear functions;
- its parameters, also called **weights**, were not written by hand. They were **learned** during **training**: the network was shown millions of examples, and the weights were adjusted little by little so that its outputs would resemble the expected answers.

The model used here, `d1-omni-600M`, has **587 143 681 parameters**, roughly 600 million, hence the "600M" in its name. Once training is finished, these weights are frozen. Using the model only consists of **evaluating the function** on a new input. This is called **inference**.

The key point for this project is the following. The function is entirely known: we have all the weights and all the operations. But with 600 million numbers, nobody can "read" why it returns a given result. That is what the project seeks to make possible.

---

## 3. Tensors: the arrays of numbers the network manipulates

A **tensor** is an array of numbers with one or more dimensions:

| Number of dimensions | Common name | Example shape |
|---|---|---|
| 0 | scalar | `()`, for example the probability 0.9974 |
| 1 | vector | `(1024,)`, a list of 1024 numbers |
| 2 | matrix | `(36, 1024)`, 36 rows of 1024 numbers |
| 3 or more | tensor | `(1, 36, 1024)` |

The **shape** gives the size of each dimension. In this project, it is written in parentheses. For example, `(36, 1024)` means "36 text positions, each described by 1024 numbers".

The **PyTorch** library (`import torch`, line 10 of `main.py`) provides tensors and all the operations on them. The d1 model is written with PyTorch.

---

## 4. Numerical precision: float32 or float16

A computer stores a decimal number on a fixed number of bits:

- **float32** uses 32 bits, about 7 significant digits;
- **float16** uses 16 bits, about 3 significant digits, and takes half as much memory.

At each operation, the result is rounded to the available precision. Over billions of operations, these roundings accumulate.

The model was trained in float32, and that is the precision we use (`DTYPE = torch.float32`, line 28). Later on, we will compare internal values that are very close to each other. We then want an observed difference to come from the computation itself, not from rounding.

---

## 5. The device: which processor runs the computation

A neural network essentially performs matrix multiplications. A **GPU** (graphics processor) performs thousands of them in parallel, whereas a **CPU** handles only a few at a time.

- On a Mac with Apple silicon, access to the GPU goes through **MPS** (*Metal Performance Shaders*).
- On line 24 of `main.py`, we choose MPS if it is available, otherwise the CPU.
- On line 49, `model.to(DEVICE)` copies all the weights into the memory of the chosen device. The weights and the data must be on the same device to be combined.

The same computation can give very slightly different results on CPU and on MPS: the operations are not executed in the same order, so the roundings differ. Step 1 will measure these differences.

---

## 6. Hugging Face, revisions and `trust_remote_code`

**Hugging Face Hub** is a platform that hosts models. Each model is a git repository, like a code repository. The d1 repository contains:

- `model.safetensors`, the 587 million weights (2.35 GB);
- `config.json`, the description of the architecture: number of layers, sizes, etc.;
- `tokenizer.json`, the splitting of text into tokens (see section 7);
- Python files (`modeling_d1.py`, `encoder.py`, `prompt.py`, etc.), which contain **the code of the function** itself.

The **transformers** library knows how to download and load these repositories. That is the role of `AutoModel.from_pretrained(...)`, line 46. On the first run, everything is downloaded into `~/.cache/huggingface`. After that, everything is read locally.

Two parameters of this call deserve an explanation:

- **`trust_remote_code=True`.** The d1 architecture is recent and is not included in transformers. Its code is provided by the model repository, and transformers executes it. In other words, **we execute Python code downloaded from the internet**. This is a real risk: if the repository changed, different code would run on the machine.
- **`revision=REVISION`** (line 21). This is the identifier of a precise git commit of the repository. This way we are certain to always use the same weights and the same code, the code that has been reviewed. It is both a security measure and a condition for reproducibility.

---

## 7. Tokenization: from text to numbers

A neural network only manipulates numbers. Text must therefore be converted, in two stages:

1. It is **split into tokens**, pieces of words taken from a fixed vocabulary. The d1 vocabulary has 65 536 of them.
2. Each token is replaced by its **identifier** (*id*), that is, its number in the vocabulary.

A real example, taken from the first case:

| Text | Tokens | Ids |
|---|---|---|
| `The sky is blue.` | `The`, `Ġsky`, `Ġis`, `Ġblue`, `.` | 1098, 12123, 856, 7043, 523 |

The symbol `Ġ` means "preceded by a space". `Ġsky` and `sky` are two different tokens.

There are also **special tokens**, which correspond to no text and serve as tags: start of sequence, start of context, start of question, etc. The d1 code uses them to structure the input (see section 11).

---

## 8. The embedding: from ids to vectors

An id like 12123 is just a number. It says nothing about the meaning of `Ġsky`. The first operation of the network is therefore the **embedding**: a large table of 65 536 rows by 1024 columns, which associates each id with a vector of 1024 numbers. This table is part of the learned weights.

After this step, our sequence of 36 ids becomes a tensor of shape `(36, 1024)`. The rest of the computation transforms this array.

---

## 9. The forward pass

A **forward pass** is the evaluation of the function, from input to output: the tokens go through the embedding, then through all the layers of the network, and we obtain the output. The weights are not modified.

Two details of `main.py` relate to it:

- **`model.eval()`** (line 53) switches the model to evaluation mode. Some mechanisms are only used for training: *dropout*, for example, sets values to zero at random. In evaluation mode, they are disabled, and the same input always gives the same output.
- **`model.probabilities(...)`** (line 69) performs a complete forward pass and returns the probabilities.

---

## 10. Generative model or decision model

The best-known models, like ChatGPT, are **generative**. They produce an answer token by token: one forward pass gives the next token, it is appended to the input, and the process starts again, and so on. They are **causal**, meaning that each position only "sees" the tokens that precede it.

```
Generative (causal):     "The sky is"  → pass →  "blue"  → pass →  "."  → ...
Decision (d1):           context + question + options  → ONE pass →  one score per option
```

d1 is a **decision model**:

- it generates no text;
- all the possible options are part of the input, and a single forward pass gives a score for each one;
- its main network is a **bidirectional encoder**: each position can read all the others, before as well as after it.

This is convenient for our project. There is only one computation to understand per decision, and the answer is not buried in free text that would need to be analyzed.

---

## 11. How d1 asks a yes/no question

A **`noul`** question is a yes/no question (line 63). The d1 code turns the context, the question and the two options into **a single sequence of tokens**. Here is the one for the first case, simplified:

```
<start> <context> The sky is blue. <question> Is the sky blue?
        <option> <mask> false: no, the statement does not hold </option>
        <option> <mask> true: yes, the statement holds </option> <decision>
```

The real sequence, token by token, is given in [README.md](README.md#what-the-model-receives). It shows that:

- each option is preceded by a special token **`<mask>`**, called a **marker** here;
- the context and the question have no closing tag: the next tag serves that purpose.

The network processes the whole sequence at once:

```
tokens (36)  →  embedding (36, 1024)  →  trunk: 16 layers (36, 1024)
             →  decision head (36, 1024)  →  reading at the 2 markers (2, 1024)
             →  scorer  →  2 logits
```

- The **trunk** is the main part of the network: 16 layers that progressively transform the vectors. Thanks to bidirectionality, the vector of each marker can integrate information from the context, the question and its option.
- The **decision head** is a small final network. It reads the vector at the position of each marker and derives **a single number per option** from it, called a **logit**.

The internal details of the trunk and the head will be explained in step 1.

---

## 12. From logits to probabilities: the softmax

A **logit** is a raw score, without unit. It can be negative, and only the difference between logits has meaning. To obtain positive probabilities that sum to 1, we apply the **softmax**:

$$P(\text{option}_i) = \frac{e^{z_i}}{\sum_j e^{z_j}}$$

Numerical example with two logits $z = [1, 3]$:

- $e^1 \approx 2.72$ and $e^3 \approx 20.09$, whose sum is $22.81$;
- the probabilities are therefore $[2.72 / 22.81,\ 20.09 / 22.81] = [0.119,\ 0.881]$.

The option with the largest logit is the most probable.

### Temperature

Before the softmax, d1 divides the logits by a **temperature** $T$. With $T = 2$, the logits $[1, 3]$ become $[0.5, 1.5]$, and the probabilities go from $[0.119, 0.881]$ to $[0.269, 0.731]$. A temperature greater than 1 therefore makes the model less categorical.

The value of $T$ was tuned by the model's authors so that the probabilities are **calibrated**. This means that, among all the times the model announces 0.8, it is right about 80% of the time. For a yes/no question on text, $T = 1.666$.

### The two-option case

With only two options, the softmax simplifies. Everything depends on the **difference** between the two logits:

$$P(\text{yes}) = \frac{1}{1 + e^{-(z_\text{true} - z_\text{false})/T}}$$

This S-shaped function is called the **sigmoid**. The whole decision therefore comes down to **a single number**, $z_\text{true} - z_\text{false}$:

- if it is positive, the answer is *yes*;
- if it is negative, the answer is *no*;
- the further it is from zero, the more confident the model is.

By inverting the formula from the probabilities obtained, we recover this difference for our two cases:

| Context | P(yes) | $z_\text{true} - z_\text{false}$, deduced |
|---|---|---|
| The sky is blue. | 0.9974 | ≈ 9.90 |
| The sky is green. | 0.6486 | ≈ 1.02 |

The following steps will try to explain where this number comes from: which parts of the computation push it up, and which push it down.

---

## 13. A decision and a probability are not an explanation

On line 72, the decision is simply the most probable option. The script then prints P(yes), P(no) and the decision.

In the second case, the model answers *yes* with P(yes) = 0.65, even though the context states that the sky is green. This shows that the answer is not a simple reading of the context: what the model learned about the world during its training also weighs in the computation.

But **these three numbers do not say why**. Did the model ignore the word "green"? Did it read it, then let it be overridden by stronger knowledge? Or did it understand the question as being about the world, not about the text? The confidence score does not allow us to decide.

This is precisely the thesis of the project ([doc/GOAL.md](../doc/GOAL.md)). To answer, we have to open the function and examine the computations it actually performs. This work begins in step 1.

---

## 14. Reproducibility of the environment: uv

**uv** is a Python project manager. It relies on two files:

- `pyproject.toml` lists the project's dependencies: `torch`, `transformers` and `torchvision` (the README explains why the latter is needed);
- `uv.lock` freezes the exact version of each installed library, including the dependencies of those dependencies.

`uv run step_0/main.py` runs the script in this precise environment. Combined with the pinned model revision, we get the same code, the same weights and the same libraries on every run.

---

## 15. Rereading `main.py` with these concepts

| Lines | What happens | Section |
|---|---|---|
| 10, 13 | Import of PyTorch and of the Hugging Face model loader | 3, 6 |
| 16, 21 | The model to load and its exact revision | 6 |
| 24 | Choice of device: MPS or CPU | 5 |
| 28 | Choice of precision: float32 | 4 |
| 35-38 | The cases, as data: one context and one question each | 1 |
| 46 | Download or read from cache, then loading of the weights and the code | 6 |
| 49 | Copy of the weights to the device | 5 |
| 53 | Switch to evaluation mode | 9 |
| 63 | Construction of a `noul` (yes/no) question | 11 |
| 69 | One forward pass: tokenization, embedding, trunk, head, softmax | 7 to 12 |
| 72 | Decision: the most probable option | 13 |

---

## Glossary

| Term | Definition |
|---|---|
| **Bidirectional** | Said of a network in which each position can read all the others, before and after it. |
| **Calibration** | Property of a model's probabilities that match its actual frequency of correct answers. |
| **Causal** (model) | Said of a network in which each position only reads the preceding positions. This is the case for generative models. This meaning is different from "causal" in *causal interpretability*. |
| **Context** (*state*) | The text the question is about. |
| **Decision head** | Small final network that turns the markers' vectors into logits. |
| **Decision model** | Model that scores options provided in the input, in one forward pass, without generating text. |
| **Device** | The processor that runs the computation: CPU, GPU, MPS. |
| **Embedding** | Learned table that associates each token id with a vector of numbers (here 1024). |
| **float32 / float16** | Formats for decimal numbers on 32 or 16 bits. They differ in precision and memory. |
| **Forward pass** | Evaluation of the network, from input to output. |
| **Generative model** | Model that produces its answer token by token, through successive forward passes. |
| **Inference** | Use of a trained model on a new input, without modifying its weights. |
| **Logit** | Raw score of an option, before transformation into a probability. |
| **Marker** (`<mask>`) | Special token placed before each option, whose vector is read by the decision head. |
| **MPS** | Interface for accessing the GPU of Macs with Apple silicon. |
| **`noul`** | Yes/no question type in d1. |
| **Parameters / weights** | The learned numbers that define the network's function. |
| **Revision** | Identifier of a precise commit of a repository, which freezes weights and code. |
| **Sigmoid** | $\sigma(x) = 1 / (1 + e^{-x})$, the form the softmax takes with two options. |
| **Softmax** | Transformation of logits into positive probabilities that sum to 1. |
| **Temperature** | Divisor applied to the logits before the softmax, which sets the displayed confidence. |
| **Tensor** | Array of numbers with one or more dimensions, described by its shape. |
| **Token / id** | Piece of text from the vocabulary, and its number. |
| **Training** | Phase, prior to this project, during which the weights were adjusted on examples. |
| **Trunk** | Main part of the network (16 layers), which transforms the vectors of all positions. |
| **`trust_remote_code`** | Option that allows transformers to execute the Python code provided by the model repository. |
