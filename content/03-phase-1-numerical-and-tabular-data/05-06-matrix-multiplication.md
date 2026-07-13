---
kind: "kata"
id: "5-6"
number: "5.6"
title: "Matrix multiplication"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "5"
chapter_title: "NumPy for processing"
---

```python
A = np.array([
    [1, 2],
    [3, 4],
])

B = np.array([
    [10, 20],
    [30, 40],
])

print("elementwise:\n", A * B)
print("matrix product:\n", A @ B)
```

**Question:** Why is `A * B` not matrix multiplication?

Because NumPy reserves `*` for elementwise multiplication. `@` expresses linear-algebra multiplication.

Compatibility:

```text
(m, n) @ (n, p) -> (m, p)
```

---

