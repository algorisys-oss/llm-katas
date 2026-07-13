---
kind: "kata"
id: "5-1"
number: "5.1"
title: "Create arrays"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "5"
chapter_title: "NumPy for processing"
---

```python
import numpy as np

zeros = np.zeros((2, 3))
ones = np.ones((2, 3))
sequence = np.arange(0, 10, 2)
spaced = np.linspace(0, 1, 5)

print(zeros)
print(ones)
print(sequence)
print(spaced)
```

**Question:** What is the conceptual difference between `arange` and `linspace`?

- `arange(start, stop, step)` controls the step.
- `linspace(start, stop, count)` controls the number of points.

---

