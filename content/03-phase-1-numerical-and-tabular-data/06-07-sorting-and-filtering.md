---
kind: "kata"
id: "6-7"
number: "6.7"
title: "Sorting and filtering"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "6"
chapter_title: "Machine-learning processing with pandas"
---

```python
high_spenders = (
    customers
    .query("monthly_spend >= 4000")
    .sort_values("monthly_spend", ascending=False)
)

print(high_spenders)
```

---

