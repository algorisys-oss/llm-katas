---
kind: "kata"
id: "17-3"
number: "17.3"
title: "Scaled dot-product attention"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "17"
chapter_title: "Queries, keys, values, and attention"
---

\[
Attention(Q,K,V) = softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V
\]

Why divide by `√d_k`?

As vector dimension grows, dot-product magnitude tends to grow. Large logits can make softmax extremely sharp and gradients less useful. Scaling controls magnitude.

```yappy
---
title: Scaled dot-product attention
layout: tree-down
vSpacing: 44
hSpacing: 34
---
x [rect] "X (token vectors)" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 230, height: 50, textAlign: "center", verticalAlign: "middle" }
q [rect] "Q = X Wq" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 150, height: 48, textAlign: "center", verticalAlign: "middle" }
k [rect] "K = X Wk" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 150, height: 48, textAlign: "center", verticalAlign: "middle" }
v [rect] "V = X Wv" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 150, height: 48, textAlign: "center", verticalAlign: "middle" }
scores [rect] "scores = Q K^T / sqrt(d_k)" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 260, height: 50, textAlign: "center", verticalAlign: "middle" }
weights [rect] "weights = softmax(scores)" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 260, height: 50, textAlign: "center", verticalAlign: "middle" }
out [rect] "output = weights x V" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 230, height: 50, textAlign: "center", verticalAlign: "middle" }
x -> q
x -> k
x -> v
q -> scores
k -> scores
scores -> weights
weights -> out
v -> out
```

Queries and keys produce the scores; the values carry the content that the weights
combine.

---

