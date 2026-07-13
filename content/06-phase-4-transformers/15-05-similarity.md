---
kind: "kata"
id: "15-5"
number: "15.5"
title: "Similarity"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "15"
chapter_title: "From text to tokens and embeddings"
---

Cosine similarity compares direction:

\[
cos(a,b) = \frac{a \cdot b}{\|a\|\|b\|}
\]

```python
import numpy as np


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    if denominator == 0:
        raise ValueError("cosine similarity is undefined for a zero vector")
    return float(np.dot(a, b) / denominator)


print(cosine_similarity(np.array([1, 0]), np.array([1, 0])))
print(cosine_similarity(np.array([1, 0]), np.array([0, 1])))
print(cosine_similarity(np.array([1, 0]), np.array([-1, 0])))
```

Expected:

```text
1.0
0.0
-1.0
```

---

