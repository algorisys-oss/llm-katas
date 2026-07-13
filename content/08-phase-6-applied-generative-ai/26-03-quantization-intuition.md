---
kind: "kata"
id: "26-3"
number: "26.3"
title: "Quantization intuition"
phase_id: "phase-6-applied-generative-ai"
phase_title: "Phase 6 — Applied generative AI"
chapter: "26"
chapter_title: "Run a local model with LM Studio"
---

A model's weights may be stored at lower precision to reduce memory and sometimes improve inference speed.

Rough intuition:

```text
higher precision → more memory, potentially better fidelity
lower precision  → less memory, possible quality loss
```

Actual memory includes more than weight files:

- Runtime buffers
- KV cache
- Activations
- Context length
- Batch size
- Backend overhead

---

