---
kind: "kata"
id: "6-8"
number: "6.8"
title: "Merge"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "6"
chapter_title: "Machine-learning processing with pandas"
---

```python
support = pd.DataFrame({
    "customer_id": [101, 101, 102, 105],
    "tickets": [1, 2, 4, 6],
})

support_summary = support.groupby("customer_id", as_index=False)["tickets"].sum()
combined = customers.merge(support_summary, on="customer_id", how="left")
combined["tickets"] = combined["tickets"].fillna(0)

print(combined)
```

**Question:** Why use a left join?

We want to preserve every customer, including customers with no support row.

---

