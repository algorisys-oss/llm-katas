---
kind: "kata"
id: "18-2"
number: "18.2"
title: "Shape transformation"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "18"
chapter_title: "Multi-head attention, residuals, normalization, and FFN"
---

Suppose:

```text
d_model = 64
num_heads = 8
head_dim = 8
```

The model projects to Q/K/V, then reshapes:

```text
(B, T, 64)
→ (B, T, 8, 8)
→ (B, 8, T, 8)
```

Attention is calculated independently per head.

Outputs are concatenated back:

```text
(B, 8, T, 8)
→ (B, T, 64)
```

---

