---
kind: "kata"
id: "19-1"
number: "19.1"
title: "Logits and probabilities"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "19"
chapter_title: "Temperature, Top-K, and Top-P"
---

The model outputs one logit per vocabulary token.

Example:

```text
cat:  4.0
dog:  3.5
car:  1.0
```

Softmax turns logits into probabilities.

---

