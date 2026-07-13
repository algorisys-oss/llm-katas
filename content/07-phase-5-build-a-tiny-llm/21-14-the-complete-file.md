---
kind: "kata"
id: "21-14"
number: "21.14"
title: "The complete file"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

Adding the blocks from 21.1–21.13 in order gives the full
`src/transformer/tinyllm.py`:

```text
tinyllm.py
├── imports + Config                     21.1
├── class CharacterTokenizer             21.2
├── class TextDataset                    21.3
├── class CausalSelfAttention            21.4
├── class FeedForward                    21.5
├── class TransformerBlock               21.6
├── class TinyLLM
│   ├── __init__ + _initialize_weights   21.7
│   ├── forward                          21.8
│   └── generate                         21.9
├── def choose_device / estimate_loss    21.10
├── def save_checkpoint / load_checkpoint 21.11
├── def train                            21.12
└── def generate / parse_arguments / main 21.13
```

You built a decoder-only Transformer language model from scratch — and every part
of it is a Phase 4 concept expressed as code, not a black box:

- token and position embeddings (15–16),
- masked multi-head attention (17–18),
- residuals and layer normalization (18),
- temperature / top-k / top-p sampling (19).

Chapter 22 trains this file, generates from it, and walks the training loop back
one question at a time.
