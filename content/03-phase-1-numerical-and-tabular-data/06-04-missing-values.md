---
kind: "kata"
id: "6-4"
number: "6.4"
title: "Missing values"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "6"
chapter_title: "Machine-learning processing with pandas"
---

```python
print(customers.isna().sum())
```

A simple imputation:

```python
customers["age"] = customers["age"].fillna(customers["age"].median())
customers["monthly_spend"] = customers["monthly_spend"].fillna(
    customers["monthly_spend"].median()
)
```

**Question:** Why median instead of mean?

The median is less influenced by large outliers. But there is no universal winner; the choice must match the data-generating process.

### Critical leakage warning

Do not calculate imputation values using the complete dataset before splitting. The validation/test distribution would influence training.

Correct production approach:

1. Split data.
2. Fit the imputer only on training data.
3. Apply it to validation/test data.

scikit-learn pipelines will help us do this safely.

---

