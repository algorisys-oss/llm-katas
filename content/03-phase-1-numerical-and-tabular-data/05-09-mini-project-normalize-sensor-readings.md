---
kind: "kata"
id: "5-9"
number: "5.9"
title: "Mini-project: normalize sensor readings"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "5"
chapter_title: "NumPy for processing"
---

```python
import numpy as np

readings = np.array([
    [22.1, 45.0, 1012.0],
    [23.5, 47.0, 1008.0],
    [21.8, 49.0, 1015.0],
    [24.2, 44.0, 1005.0],
])

means = readings.mean(axis=0)
stds = readings.std(axis=0)
normalized = (readings - means) / stds

print("means:", means)
print("stds:", stds)
print("normalized:\n", normalized)
```

### Questions

1. Why compute along `axis=0`?
2. What would `axis=1` mean?
3. What happens if one column has zero variance?

<details>
<summary>Answers</summary>

1. Each column is one feature; we want one mean and standard deviation per feature.
2. It would normalize each row relative to the values within that sample, usually changing the problem meaning.
3. Division by zero. A production pipeline must detect constant columns or use a library transformer that handles the case.

</details>

---

