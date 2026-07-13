---
kind: "kata"
id: "5-4"
number: "5.4"
title: "Broadcasting"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "5"
chapter_title: "NumPy for processing"
---

```python
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
])

bias = np.array([10, 20, 30])
print(matrix + bias)
```

NumPy conceptually aligns shapes from the right:

```text
matrix: (2, 3)
bias:      (3)
```

The bias is applied to each row.

### Broadcasting compatibility rule

For each aligned dimension, sizes must either:

- match, or
- one of them must be 1.

Try:

```python
column_bias = np.array([[100], [200]])
print(matrix + column_bias)
```

Shapes:

```text
(2, 3)
(2, 1)
```

The single column expands conceptually across columns.

---

