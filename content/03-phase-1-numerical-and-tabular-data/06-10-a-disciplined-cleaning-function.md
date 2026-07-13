---
kind: "kata"
id: "6-10"
number: "6.10"
title: "A disciplined cleaning function"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "6"
chapter_title: "Machine-learning processing with pandas"
---

```python
from __future__ import annotations

import pandas as pd


def clean_customer_data(df: pd.DataFrame) -> pd.DataFrame:
    required = {"customer_id", "age", "city", "monthly_spend", "churned"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    result = df.copy()
    result["city"] = result["city"].astype("string").str.strip().str.title()
    result["age"] = pd.to_numeric(result["age"], errors="coerce")
    result["monthly_spend"] = pd.to_numeric(
        result["monthly_spend"], errors="coerce"
    )

    result = result.drop_duplicates(subset=["customer_id"], keep="last")
    result = result[result["age"].between(18, 100) | result["age"].isna()]

    return result.reset_index(drop=True)
```

Notice that this function does not learn medians. Data validation and train-fitted preprocessing are separate concerns.

---

