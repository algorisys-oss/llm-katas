---
kind: "kata"
id: "16-2"
number: "16.2"
title: "Learned positional embeddings"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "16"
chapter_title: "Positional encoding"
---

A simple approach gives each position a learned vector.

```python
import torch
from torch import nn

max_sequence_length = 128
d_model = 32

position_embedding = nn.Embedding(max_sequence_length, d_model)
positions = torch.arange(5)
print(position_embedding(positions).shape)
```

Token and position vectors are added:

```python
x = token_embedding(token_ids) + position_embedding(positions)
```

```yappy
---
title: Token and position embeddings are added
layout: tree-down
vSpacing: 50
hSpacing: 46
---
tok [rect] "token embedding (token_ids)" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 250, height: 52, textAlign: "center", verticalAlign: "middle" }
pos [rect] "position embedding (positions)" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 250, height: 52, textAlign: "center", verticalAlign: "middle" }
add [rect] "element-wise add (+)" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 200, height: 48, textAlign: "center", verticalAlign: "middle" }
x [rect] "x  (Transformer input, same d_model)" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 300, height: 52, textAlign: "center", verticalAlign: "middle" }
tok -> add
pos -> add
add -> x
```

Why addition instead of concatenation?

- Addition preserves `d_model`.
- The network can learn to combine token and position information in the shared representation.
- Concatenation is possible but changes downstream dimensions and design.

---

