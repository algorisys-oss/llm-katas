---
kind: "kata"
id: "9-10"
number: "9.10"
title: "Exercises"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "9"
chapter_title: "Linear regression: build a numeric predictor"
---

1. Add a large outlier and compare MAE and RMSE.
2. Standardize the features and inspect how coefficients change.
3. Add a quadratic feature `x²` using `PolynomialFeatures`.
4. Compare `LinearRegression`, `Ridge`, and `Lasso`.

```python
from sklearn.linear_model import Lasso, Ridge
from sklearn.preprocessing import PolynomialFeatures
```

---

