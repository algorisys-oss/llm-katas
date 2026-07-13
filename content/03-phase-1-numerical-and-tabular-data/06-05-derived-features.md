---
kind: "kata"
id: "6-5"
number: "6.5"
title: "Derived features"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "6"
chapter_title: "Machine-learning processing with pandas"
---

```python
customers["annual_spend"] = customers["monthly_spend"] * 12
customers["high_value"] = (customers["monthly_spend"] >= 5000).astype(int)
```

**Question:** Is `high_value` new information?

Not fundamentally; it is derived from monthly spend. It may still help some models represent a useful threshold.

---

