---
kind: "kata"
id: "12-6"
number: "12.6"
title: "Error analysis"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "12"
chapter_title: "Validation, regularization, and leakage"
---

Do not stop at one metric. Build a table of mistakes:

```python
import pandas as pd

errors = pd.DataFrame({
    "text": X_test,
    "actual": y_test,
    "predicted": predictions,
})

print(errors[errors["actual"] != errors["predicted"]])
```

Ask:

- Which subgroups fail?
- Are labels incorrect?
- Is the input ambiguous?
- Is a critical feature missing?
- Is the threshold wrong?
- Is the metric hiding the real cost?

---

