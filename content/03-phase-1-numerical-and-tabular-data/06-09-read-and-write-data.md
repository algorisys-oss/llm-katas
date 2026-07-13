---
kind: "kata"
id: "6-9"
number: "6.9"
title: "Read and write data"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "6"
chapter_title: "Machine-learning processing with pandas"
---

```python
customers.to_csv("data/customers_clean.csv", index=False)
loaded = pd.read_csv("data/customers_clean.csv")
```

Prefer columnar formats such as Parquet for larger analytical workflows when your environment supports them:

```python
# Requires a Parquet engine such as pyarrow.
# customers.to_parquet("data/customers_clean.parquet", index=False)
```

---

