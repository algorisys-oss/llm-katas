---
kind: "chapter"
id: "ch-21"
number: "21"
title: "Build the TinyLLM step by step"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
---

We now turn every concept from Phase 4 into one working module,
`src/transformer/tinyllm.py` — but **one component at a time**, not as a wall of
code.

Create the file and add each block from the steps below in order (separate
top-level classes and functions with a blank line, as usual). Together they form
the complete model you will train in chapter 22. The order follows the component
list from 20.2:

```text
tinyllm.py
  Config               hyperparameters                         (21.1)
  CharacterTokenizer   text <-> token IDs                      (21.2)
  TextDataset          batches of (input, target)              (21.3)
  CausalSelfAttention  masked multi-head attention             (21.4)
  FeedForward          per-position MLP                        (21.5)
  TransformerBlock     norm -> attn -> norm -> FFN + residuals (21.6)
  TinyLLM              embeddings, blocks, head, forward, gen  (21.7-21.9)
  training utilities   device, loss, checkpoints, loop         (21.10-21.12)
  command-line entry   train / generate                        (21.13)
```

Nothing here is new theory — it is the Phase 4 ideas written as code you can run.
Because it uses PyTorch, every block is marked **run locally**.
