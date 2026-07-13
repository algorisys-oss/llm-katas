---
kind: "kata"
id: "17-4"
number: "17.4"
title: "Work it through with NumPy"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "17"
chapter_title: "Queries, keys, values, and attention"
---

```python
import numpy as np


def softmax(x: np.ndarray, axis: int = -1) -> np.ndarray:
    shifted = x - np.max(x, axis=axis, keepdims=True)
    exp = np.exp(shifted)
    return exp / exp.sum(axis=axis, keepdims=True)


# Three tokens, each represented by four values.
X = np.array([
    [1.0, 0.0, 1.0, 0.0],
    [0.0, 1.0, 1.0, 0.0],
    [1.0, 1.0, 0.0, 1.0],
])

Wq = np.array([
    [1.0, 0.0],
    [0.0, 1.0],
    [1.0, 0.0],
    [0.0, 1.0],
])

Wk = np.array([
    [1.0, 0.0],
    [0.0, 1.0],
    [0.5, 0.5],
    [0.0, 1.0],
])

Wv = np.array([
    [1.0, 0.0],
    [0.0, 1.0],
    [1.0, 1.0],
    [0.5, 0.5],
])

Q = X @ Wq
K = X @ Wk
V = X @ Wv

scores = Q @ K.T / np.sqrt(K.shape[-1])
weights = softmax(scores, axis=-1)
output = weights @ V

np.set_printoptions(precision=3, suppress=True)
print("Q:\n", Q)
print("K:\n", K)
print("V:\n", V)
print("scores:\n", scores)
print("weights:\n", weights)
print("row sums:", weights.sum(axis=-1))
print("output:\n", output)
```

### Questions

1. Why does every attention-weight row sum to 1?
2. What does one row represent?
3. Why is the output a weighted combination of values rather than keys?

<details>
<summary>Answers</summary>

1. Softmax converts each score row into a probability-like distribution.
2. For one query token, it shows how much attention is assigned to every source token.
3. Keys are used for matching; values carry the content to combine.

</details>

---

