---
kind: "kata"
id: "9-5"
number: "9.5"
title: "Multiple features"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "9"
chapter_title: "Linear regression: build a numeric predictor"
---

For area, bedrooms, and age:

\[
\hat{y} = w_1x_1 + w_2x_2 + w_3x_3 + b
\]

Vector form:

\[
\hat{y} = Xw + b
\]

Use scikit-learn:

```python
import numpy as np
from sklearn.linear_model import LinearRegression

# Columns: area_sq_ft, bedrooms, age_years
X = np.array([
    [650, 1, 12],
    [800, 2, 10],
    [1000, 2, 8],
    [1200, 3, 6],
    [1500, 3, 4],
    [1800, 4, 2],
], dtype=float)

# Example prices in lakh rupees
prices = np.array([45, 56, 72, 86, 110, 135], dtype=float)

model = LinearRegression()
model.fit(X, prices)

new_house = np.array([[1300, 3, 5]], dtype=float)
predicted_price = model.predict(new_house)[0]

print("coefficients:", model.coef_)
print("intercept:", model.intercept_)
print(f"predicted price: ₹{predicted_price:.2f} lakh")
```

### Interpretation caution

A coefficient is the modeled change associated with one feature while holding other included features fixed. Correlated features can make coefficients unstable or counterintuitive.

---

