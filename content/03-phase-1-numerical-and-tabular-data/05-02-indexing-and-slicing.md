---
kind: "kata"
id: "5-2"
number: "5.2"
title: "Indexing and slicing"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "5"
chapter_title: "NumPy for processing"
---

```python
x = np.array([
    [10, 11, 12],
    [20, 21, 22],
    [30, 31, 32],
])

print(x[1, 2])      # row 1, column 2
print(x[:, 1])      # all rows, column 1
print(x[0:2, :])    # first two rows
print(x[x > 20])    # boolean selection
```

### Socratic checkpoint

Predict the shapes:

```python
x[:, 1].shape
x[:, 1:2].shape
```

<details>
<summary>Answer</summary>

- `x[:, 1]` has shape `(3,)`.
- `x[:, 1:2]` has shape `(3, 1)`.

Selecting one index removes that axis; slicing preserves it.

</details>

This distinction matters when a model expects a 2D feature matrix.

---

