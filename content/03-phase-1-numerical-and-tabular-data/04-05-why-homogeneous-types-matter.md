---
kind: "kata"
id: "4-5"
number: "4.5"
title: "Why homogeneous types matter"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "4"
chapter_title: "Python list vs NumPy array vs tensor"
---

When every value has the same type and fixed size, the library can arrange values compactly and apply optimized operations.

```python
x = np.array([1, 2, 3], dtype=np.int32)
print(x.nbytes)
```

Three 32-bit integers use 12 data bytes.

Python integers are richer objects and usually require much more overhead.

---

