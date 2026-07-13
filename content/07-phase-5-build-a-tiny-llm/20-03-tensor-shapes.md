---
kind: "kata"
id: "20-3"
number: "20.3"
title: "Tensor shapes"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "20"
chapter_title: "TinyLLM design before code"
---

Let:

```text
B = batch size
T = sequence length
C = model dimension
V = vocabulary size
```

Flow:

```text
token IDs:                 (B, T)
token embeddings:          (B, T, C)
position embeddings:       (T, C)
Transformer activations:   (B, T, C)
logits:                    (B, T, V)
targets:                   (B, T)
```

Cross-entropy is computed after flattening:

```text
logits:  (B*T, V)
targets: (B*T)
```

---

