---
kind: "kata"
id: "4-2"
number: "4.2"
title: "Predict before running"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "4"
chapter_title: "Python list vs NumPy array vs tensor"
---

What does this produce?

```python
print([1, 2, 3] * 2)
print(np.array([1, 2, 3]) * 2)
```

<details>
<summary>Answer</summary>

```text
[1, 2, 3, 1, 2, 3]
[2 4 6]
```

A Python list treats `* 2` as repetition. A NumPy array performs elementwise multiplication.

</details>

---

