---
kind: "kata"
id: "18-5"
number: "18.5"
title: "Activation vectors versus parameters"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "18"
chapter_title: "Multi-head attention, residuals, normalization, and FFN"
---

This distinction is essential.

### Parameters

Learned, stored values:

- Embedding table
- Q/K/V projection weights
- FFN weights
- Layer-normalization scale and bias

### Activations

Intermediate values produced for a particular input:

- Token representations
- Q/K/V tensors
- Attention scores and outputs
- FFN hidden vectors
- Logits

Parameters persist across requests. Activations depend on the current batch and dominate runtime memory for long contexts and large batches.

---

