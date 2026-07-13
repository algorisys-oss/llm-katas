---
kind: "kata"
id: "17-2"
number: "17.2"
title: "Shapes"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "17"
chapter_title: "Queries, keys, values, and attention"
---

Let:

```text
batch B = 2
sequence T = 4
model dimension C = 8
head dimension H = 4
```

Input:

```text
X: (B, T, C)
```

Projection matrices:

```text
Wq, Wk, Wv: (C, H)
```

Projected tensors:

```text
Q, K, V: (B, T, H)
```

Attention scores:

```text
Q @ Kᵀ: (B, T, T)
```

The final `(T, T)` matrix means each sequence position scores every sequence position.

---

