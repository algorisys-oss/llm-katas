---
kind: "kata"
id: "9-7"
number: "9.7"
title: "Understand the metrics"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "9"
chapter_title: "Linear regression: build a numeric predictor"
---

### Mean absolute error

\[
MAE = \frac{1}{n}\sum_i |y_i - \hat{y}_i|
\]

It is in the same units as the target.

### Root mean squared error

\[
RMSE = \sqrt{\frac{1}{n}\sum_i(y_i-\hat{y}_i)^2}
\]

It gives more weight to large errors.

### R-squared

\[
R^2 = 1 - \frac{\sum_i(y_i-\hat{y}_i)^2}
                 {\sum_i(y_i-\bar{y})^2}
\]

Interpretation:

- `1`: perfect predictions on the evaluated set.
- `0`: no better than predicting the evaluated target mean in the R² definition.
- Negative: worse than that baseline.

**Question:** Is a high R² always enough?

No. Check residuals, subgroup errors, leakage, data drift, causal assumptions, and whether the metric reflects business cost.

---

