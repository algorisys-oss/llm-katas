---
kind: "kata"
id: "6-3"
number: "6.3"
title: "Select rows and columns"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "6"
chapter_title: "Machine-learning processing with pandas"
---

```python
print(customers["monthly_spend"])
print(customers[["age", "monthly_spend"]])
print(customers.loc[customers["city"] == "Pune"])
print(customers.iloc[0:3, 1:4])
```

- `.loc` uses labels and boolean conditions.
- `.iloc` uses integer positions.

---

