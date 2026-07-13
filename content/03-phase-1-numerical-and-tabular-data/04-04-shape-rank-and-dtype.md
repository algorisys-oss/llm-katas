---
kind: "kata"
id: "4-4"
number: "4.4"
title: "Shape, rank, and dtype"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "4"
chapter_title: "Python list vs NumPy array vs tensor"
---

```python
x = np.array([
    [1, 2, 3],
    [4, 5, 6],
], dtype=np.float32)

print("shape:", x.shape)
print("ndim:", x.ndim)
print("dtype:", x.dtype)
```

Expected:

```text
shape: (2, 3)
ndim: 2
dtype: float32
```

**Question:** Does `(2, 3)` mean two columns and three rows?

No. The first dimension has length 2: two rows. The second has length 3: three values per row.

---

