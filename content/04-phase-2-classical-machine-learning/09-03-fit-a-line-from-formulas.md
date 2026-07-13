---
kind: "kata"
id: "9-3"
number: "9.3"
title: "Fit a line from formulas"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "9"
chapter_title: "Linear regression: build a numeric predictor"
---

For one feature, ordinary least squares gives:

\[
w = \frac{\sum_i(x_i-\bar{x})(y_i-\bar{y})}
         {\sum_i(x_i-\bar{x})^2}
\]

\[
b = \bar{y} - w\bar{x}
\]

Implement it:

```python
from __future__ import annotations

import numpy as np


def fit_simple_linear_regression(
    x: np.ndarray,
    y: np.ndarray,
) -> tuple[float, float]:
    x = np.asarray(x, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)

    if x.ndim != 1 or y.ndim != 1:
        raise ValueError("x and y must be one-dimensional")
    if len(x) != len(y):
        raise ValueError("x and y must contain the same number of values")
    if len(x) < 2:
        raise ValueError("at least two samples are required")

    denominator = np.sum((x - x.mean()) ** 2)
    if denominator == 0:
        raise ValueError("x has zero variance; slope is undefined")

    slope = np.sum((x - x.mean()) * (y - y.mean())) / denominator
    intercept = y.mean() - slope * x.mean()
    return float(slope), float(intercept)


x = np.array([1, 2, 3, 4], dtype=float)
y = np.array([3, 5, 7, 9], dtype=float)

slope, intercept = fit_simple_linear_regression(x, y)
print(slope, intercept)
```

Expected:

```text
2.0 1.0
```

---

