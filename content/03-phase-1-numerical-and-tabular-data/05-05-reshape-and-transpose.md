---
kind: "kata"
id: "5-5"
number: "5.5"
title: "Reshape and transpose"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "5"
chapter_title: "NumPy for processing"
---

```python
x = np.arange(12)
print(x.reshape(3, 4))
print(x.reshape(2, 2, 3))
```

The number of elements must remain constant.

```python
matrix = np.arange(6).reshape(2, 3)
print(matrix)
print(matrix.T)
```

---

