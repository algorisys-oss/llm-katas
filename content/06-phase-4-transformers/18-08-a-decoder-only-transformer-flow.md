---
kind: "kata"
id: "18-8"
number: "18.8"
title: "A decoder-only Transformer flow"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "18"
chapter_title: "Multi-head attention, residuals, normalization, and FFN"
---

```yappy
---
title: Decoder-only Transformer (the block repeats x N)
layout: tree-down
vSpacing: 40
---
ids [rect] "Token IDs" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 260, height: 52, textAlign: "center", verticalAlign: "middle" }
emb [rect] "Token + position embeddings" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 260, height: 52, textAlign: "center", verticalAlign: "middle" }
attn [rect] "Masked self-attention" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 260, height: 52, textAlign: "center", verticalAlign: "middle" }
res1 [rect] "+ residual" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 260, height: 52, textAlign: "center", verticalAlign: "middle" }
ffn [rect] "Feed-forward network" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 260, height: 52, textAlign: "center", verticalAlign: "middle" }
res2 [rect] "+ residual" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 260, height: 52, textAlign: "center", verticalAlign: "middle" }
norm [rect] "Final normalization" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 260, height: 52, textAlign: "center", verticalAlign: "middle" }
proj [rect] "Linear projection to vocabulary" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 260, height: 52, textAlign: "center", verticalAlign: "middle" }
logits [rect] "Logits for next token" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 260, height: 52, textAlign: "center", verticalAlign: "middle" }
ids -> emb
emb -> attn
attn -> res1
res1 -> ffn
ffn -> res2
res2 -> norm
norm -> proj
proj -> logits
```

The four purple boxes are one Transformer block; a real model stacks **N** of them
before the final normalization.

---

