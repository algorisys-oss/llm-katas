---
kind: "kata"
id: "6-2"
number: "6.2"
title: "Inspect before transforming"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "6"
chapter_title: "Machine-learning processing with pandas"
---

```python
print(customers.head())
print(customers.shape)
print(customers.dtypes)
print(customers.info())
print(customers.describe(include="all"))
```

**Question:** Why inspect types before modeling?

A numeric-looking column may be stored as text. Missing values may force a dtype change. Category and datetime columns need deliberate handling.

---

