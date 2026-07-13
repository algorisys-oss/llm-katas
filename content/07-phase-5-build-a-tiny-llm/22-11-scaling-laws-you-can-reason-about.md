---
kind: "kata"
id: "22-11"
number: "22.11"
title: "Scaling laws you can reason about"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

Increasing these usually increases resource needs:

- Vocabulary size → larger embedding/output matrices
- `d_model` → wider matrices and activations
- Layers → more compute and parameters
- Sequence length → attention cost and activation/KV memory
- Batch size → more activation memory

Full attention score matrices grow roughly with `T²` in sequence length. Doubling context can make that component around four times larger.

---

