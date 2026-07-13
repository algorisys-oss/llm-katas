---
kind: "kata"
id: "6-1"
number: "6.1"
title: "Construct a DataFrame"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "6"
chapter_title: "Machine-learning processing with pandas"
---

```python
import pandas as pd

customers = pd.DataFrame({
    "customer_id": [101, 102, 103, 104, 105],
    "age": [28, 42, None, 35, 51],
    "city": ["Mumbai", "Pune", "Mumbai", "Nashik", "Pune"],
    "monthly_spend": [2400, 5100, 3200, None, 6800],
    "churned": [0, 1, 0, 0, 1],
})

print(customers)
```

---

