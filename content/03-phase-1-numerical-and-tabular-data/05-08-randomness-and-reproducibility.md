---
kind: "kata"
id: "5-8"
number: "5.8"
title: "Randomness and reproducibility"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "5"
chapter_title: "NumPy for processing"
---

```python
rng = np.random.default_rng(42)
print(rng.normal(size=5))
```

A seed makes the pseudorandom sequence repeatable.

Use local generator objects rather than relying on global random state.

---

