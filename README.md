# CMI — Causal Mechanistic Interpretability

Why did a model answer "yes"? This project tries to answer that question from the computation the model actually performed, without asking the model to justify itself and without calling a second model to make up an explanation.

## Why this project

This project started from a question I asked myself during a Liquid AI conference: **how can you understand why a model answered yes or no?**. And they just told me **"We don't know"**.

A decision model returns an answer and a probability. "Invest in company X: yes, 87%." But nothing tells you what that "yes" rests on. It may come from a fraud investigation mentioned in the file, from an unrelated sentence about the company's logo, or simply from the way the question was phrased. In a sensitive setting (a loan, a diagnosis, an investment), the answer and its score are not enough. You need to be able to say **why** it was given, **which elements** caused it, and **how far** the explanation can be trusted.

It is also a **learning** project for me. I built it to understand, hands-on, what goes on inside a neural network: the residual stream, attention, interventions, circuits, and what it means to "explain" a computation. That is why each step comes with a beginner's guide that covers the concepts from scratch, with numeric examples. 

## What the project does

The goal is a generic causal interpretability framework. For a given decision, it produces a natural-language justification backed by measurements:
- **the input elements that weighed in**: which sentences, which words, and in which direction;
- **the internal components of the model** through which their effect travels to the decision;
- **fidelity measures** that tell whether the explanation holds: sufficiency, necessity, specificity, stability and prediction;
- **everything needed to replay each experiment**, bit for bit.

Four rules are non-negotiable:
1. **Non-intrusion**: the model is neither retrained nor modified, and its outputs are identical with and without the framework.
2. **No self-justification**: the model is never asked to explain its decision.
3. **No third-party model** writes the explanation.
4. **Traceability**: every claim points to a recorded measurement.

The model under study is [LiquidAI/d1-omni-600M](https://huggingface.co/LiquidAI/d1-omni-600M), a 600-million-parameter decision model. It does not generate text: it reads a context and a question, and returns a probability for each option (yes or no, one choice among several, or a score).

The full objective and the definition of "done" are in [doc/GOAL.md](doc/GOAL.md). The breakdown into steps is in [doc/PLAN.md](doc/PLAN.md).

## What a justification looks like

Here is a real excerpt. Step 8 produced it for an investment question, and step 9 added the last paragraph ([full file](step_9/outputs/justifications-en/inv_fraud_2.md), [French original](step_9/outputs/justifications/inv_fraud_2.md)):

> Question: "Is company B a good investment?"
>
> The model answers **no**: P(yes) = 0.4%. Without the file, it would have answered yes (65.7%): the file flips the answer.
>
> Cited sentence: "Regulators are investigating company B for falsifying its accounts." Kept alone with the question, it restores 87% of the score. Removed, it erases 78% of it. No other sentence weighs more than 3% of its weight.
>
> Verdict: **reliable**, all five fidelity tests passed.
>
> Where the sentence's effect goes: it is read at its own positions by the convolution of the first layer, and the decision is written mostly by the first MLP of the decision head.

When an explanation fails the fidelity thresholds, it starts with an **"Unreliable explanation"** warning, followed by the thresholds it missed. The framework can tell you when an explanation should not be trusted.

## Where the project stands

The project moves forward in steps. Each step lives in its own `step_N/` folder, with a results document and a beginner's guide:
- `README.md` holds every quantified result, the commands to replay them, and which criteria were met;
- `noob-en.md` (English) and `noob-fr.md` (French, the reference version) explain the concepts for a beginner.

The scripts write their reports in French, in each step's `outputs/` folder. An English translation sits next to each report, with an `-en` suffix (`report-en.md`) or in a folder ending in `-en` (`justifications-en/`). These translations are not produced by the scripts: re-running a step only regenerates the French files.

| Step | What it adds | Main result |
|---|---|---|
| [0](step_0/README.md) Setup | The model runs locally on an Apple GPU, at a pinned revision. | "The sky is green." still gets 65% yes: the model's general knowledge competes with the given context. |
| [1](step_1/README.md) Observability | Read the model's full internal state, and the gradient of the decision. | Observation changes nothing, bit for bit; 1160 out of 1160 gradients are exact. |
| [2](step_2/README.md) Localization | On pairs of twin texts, find where the difference in decision flows. | Candidates, with no causal claim yet. |
| [3](step_3/README.md) Causal validation | Test those candidates with interventions. | Components with a proven causal role, but it takes 77 units to reproduce about 75% of the decision. |
| [4](step_4/README.md) Circuit and graph | Assemble a circuit and a causal graph. | The shared circuit covers 95% of the model: there is no small shared mechanism. |
| [5](step_5/README.md) Explanation | Turn these measurements into text, with every number traced. | One justification per pair of texts. |
| [6](step_6/README.md) Single decision | Explain a decision without a hand-written pair: which words weighed in. | Removing a few words flips 86 decisions out of 90. |
| [7](step_7/README.md) Fidelity | Five fidelity tests, with thresholds set before measuring. | Only 3 word-level explanations out of 48 are reliable. |
| [8](step_8/README.md) Sentence-level explanation | Explain with the sentences of a file rather than with words. | 11 reliable explanations out of 36, against 5 at word level. The model changes its answer when the file is rephrased in 7 groups out of 12. |
| [9](step_9/README.md) Internal computation | Follow the cited sentence inside the model, for a single decision. | Both ends of the mechanism are stable from one decision to the next; the circuit is small only for weak effects. |

### What works

- The whole computation can be observed without changing it, and every experiment replays bit for bit.
- For a yes/no question about a file, you get the answer, the sentences that tipped it, and a reliability verdict.
- The cited sentence can be followed to the internal components that carry its effect, without hand-writing a twin text.

### What does not work yet

- **Most explanations are flagged as unreliable**: 25 out of 36 at sentence level. The framework is right to flag them, but there is no solid "why" for those decisions.
- **The model itself is unstable.** Rephrasing a file often changes its answer, and unrelated sentences weigh on its decisions. A faithful explanation of an unstable decision does not make that decision reliable.
- **No small circuit for clear-cut decisions.** When a sentence weighs heavily, its effect runs through almost the whole model.
- **It is not a tool yet.** Everything relies on sets of cases written as data. Only yes/no questions in English, on text, are covered.

### What comes next

The plan is to turn this work into a tool that plugs into a decision model in production without slowing down its answers:
- **Step 10**: a log that records every request at inference time and lets it be replayed later.
- **Steps 11 and 12**: analyse a logged decision after the fact, then a whole log.
- **Step 13**: extend the analysis to multiple-choice questions and scores.
- **Step 14**: package the tool, and plug it into a second model with a different architecture.
- **Step 15**: multimodal inputs, text with an image or with audio.

## Running the project

You need [uv](https://docs.astral.sh/uv/) and Python 3.13 or later. The reference results were obtained on an Apple silicon Mac (MPS GPU), in float32. On other hardware, results may differ by a few bits.

Every script runs from the project root:

```bash
uv sync
uv run step_0/main.py
uv run step_8/verify.py
```

The exact commands for each step, and how long they take, are in that step's `README.md`. The model is downloaded from Hugging Face on the first run.
