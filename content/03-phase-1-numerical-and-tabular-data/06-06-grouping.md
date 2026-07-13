---
kind: "kata"
id: "6-6"
number: "6.6"
title: "Grouping"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "6"
chapter_title: "Machine-learning processing with pandas"
---

```python
summary = (
    customers
    .groupby("city", as_index=False)
    .agg(
        customers=("customer_id", "count"),
        average_spend=("monthly_spend", "mean"),
        churn_rate=("churned", "mean"),
    )
)

print(summary)
```

Since `churned` is 0 or 1, its mean equals the proportion of 1s.

---

