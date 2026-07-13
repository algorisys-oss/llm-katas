---
kind: "kata"
id: "17-6"
number: "17.6"
title: "Visualize the attention weights"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "17"
chapter_title: "Queries, keys, values, and attention"
---

Numbers in a printed matrix are hard to read. A heatmap makes the structure
obvious — especially the causal (lower-triangular) pattern, where each query row
can only attend to itself and earlier positions.

This snippet is self-contained so the shapes always match:

```python
import numpy as np
import matplotlib.pyplot as plt


def softmax(x: np.ndarray, axis: int = -1) -> np.ndarray:
    shifted = x - np.max(x, axis=axis, keepdims=True)
    exp = np.exp(shifted)
    return exp / exp.sum(axis=axis, keepdims=True)


rng = np.random.default_rng(0)
T, H = 6, 8
Q = rng.normal(size=(T, H))
K = rng.normal(size=(T, H))

scores = Q @ K.T / np.sqrt(H)

mask = np.triu(np.ones((T, T), dtype=bool), k=1)
masked_scores = scores.copy()
masked_scores[mask] = -np.inf
weights = softmax(masked_scores, axis=-1)

plt.imshow(weights, cmap="viridis")
plt.colorbar(label="attention weight")
plt.xlabel("key position (source)")
plt.ylabel("query position")
plt.title("Causal attention weights")
plt.savefig("models/attention_heatmap.png", dpi=120, bbox_inches="tight")
```

**What to look for:**

- The upper triangle is black (zero) — future positions are masked out.
- Each row sums to 1, so brightness within a row shows where that query looks.
- Row 0 can only attend to position 0, so it is a single bright cell; later rows
  spread attention over more positions.

Swap in your trained model's real attention weights (`weights` from the PyTorch
module in chapter 18) to inspect what each head actually learned.

---

