---
kind: "kata"
id: "15-3"
number: "15.3"
title: "Embedding vectors"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "15"
chapter_title: "From text to tokens and embeddings"
---

An embedding table contains one learned vector per token.

Suppose:

```text
vocabulary size = 10,000
d_model = 256
```

Then the embedding table shape is:

```text
(10,000, 256)
```

PyTorch:

```python
import torch
from torch import nn

vocabulary_size = 100
embedding_dimension = 16

embedding = nn.Embedding(vocabulary_size, embedding_dimension)
token_ids = torch.tensor([[4, 8, 15, 16]])

vectors = embedding(token_ids)
print(vectors.shape)
```

Expected:

```text
(batch=1, sequence=4, embedding=16)
```

---

