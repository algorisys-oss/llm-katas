---
kind: "kata"
id: "5-3"
number: "5.3"
title: "Axis thinking"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "5"
chapter_title: "NumPy for processing"
---

```python
x = np.array([
    [1, 2, 3],
    [4, 5, 6],
])

print("all:", x.sum())
print("axis 0:", x.sum(axis=0))
print("axis 1:", x.sum(axis=1))
```

A useful interpretation:

- `axis=0`: collapse rows; retain one result per column.
- `axis=1`: collapse columns; retain one result per row.

Expected:

```text
all: 21
axis 0: [5 7 9]
axis 1: [ 6 15]
```

---

