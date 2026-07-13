---
kind: "kata"
id: "17-5"
number: "17.5"
title: "Causal masking"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "17"
chapter_title: "Queries, keys, values, and attention"
---

A next-token language model must not inspect future tokens during training.

Our worked example in 17.4 has three tokens, so allowed attention is a 3×3 lower
triangular pattern:

```text
position 0 → 0
position 1 → 0,1
position 2 → 0,1,2
```

Build the mask from the same sequence length as `scores` so the shapes always
match:

```python
T = scores.shape[0]          # 3 here, from the 17.4 example
mask = np.triu(np.ones((T, T), dtype=bool), k=1)
print(mask)
```

Apply a very negative score before softmax:

```python
masked_scores = scores.copy()
masked_scores[mask] = -np.inf
masked_weights = softmax(masked_scores, axis=-1)
print(masked_weights)
```

Future positions receive zero probability after softmax. (A four-token sequence
would give a 4×4 triangular mask, and so on.)

---

