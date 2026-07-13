---
kind: "kata"
id: "15-1"
number: "15.1"
title: "Why tokenization exists"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "15"
chapter_title: "From text to tokens and embeddings"
---

A neural network consumes numbers, not raw text.

Text pipeline:

```yappy
---
title: From text to logits
layout: tree-down
vSpacing: 55
---
text [rect] "text" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 250, height: 58, textAlign: "center", verticalAlign: "middle" }
tokens [rect] "tokens (tokenizer)" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 250, height: 58, textAlign: "center", verticalAlign: "middle" }
ids [rect] "token IDs (vocab lookup)" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 250, height: 58, textAlign: "center", verticalAlign: "middle" }
vectors [rect] "embedding vectors + positions" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 250, height: 58, textAlign: "center", verticalAlign: "middle" }
transformer [rect] "Transformer blocks x N" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 250, height: 58, textAlign: "center", verticalAlign: "middle" }
logits [rect] "logits (next-token scores)" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 250, height: 58, textAlign: "center", verticalAlign: "middle" }
text -> tokens
tokens -> ids
ids -> vectors
vectors -> transformer
transformer -> logits
```

Example word-level tokenizer:

```text
"AI learns patterns"
→ ["AI", "learns", "patterns"]
→ [14, 831, 2901]
```

Modern tokenizers often use subword units rather than whole words. A rare word can be represented as several known pieces.

---

