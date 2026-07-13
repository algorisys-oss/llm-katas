---
kind: "kata"
id: "9-6"
number: "9.6"
title: "Train/test evaluation"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "9"
chapter_title: "Linear regression: build a numeric predictor"
---

```python
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

# Use the real California housing data when a download is available; fall back to
# a synthetic dataset otherwise (e.g. a browser/Pyodide sandbox with no network).
try:
    from sklearn.datasets import fetch_california_housing
    X, y = fetch_california_housing(return_X_y=True)
except Exception:
    from sklearn.datasets import make_regression
    X, y = make_regression(n_samples=1000, n_features=8, noise=15, random_state=42)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
)

model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = mean_squared_error(y_test, predictions) ** 0.5
r2 = r2_score(y_test, predictions)

print("MAE:", mae)
print("RMSE:", rmse)
print("R²:", r2)
```

We compute RMSE as `mean_squared_error(...) ** 0.5` because it works on every
scikit-learn version. Recent scikit-learn also provides a direct helper, and the
old `squared=False` argument to `mean_squared_error` is deprecated:

```python
# scikit-learn >= 1.4
from sklearn.metrics import root_mean_squared_error

rmse = root_mean_squared_error(y_test, predictions)
```

### Look at the residuals, not only the score

A single R² number hides *where* the model is wrong. Plot residuals
(`y_test - predictions`) against the predictions:

```python
import matplotlib.pyplot as plt

residuals = y_test - predictions

plt.scatter(predictions, residuals, s=10, alpha=0.5)
plt.axhline(0, color="red", linewidth=1)
plt.xlabel("predicted value")
plt.ylabel("residual (actual − predicted)")
plt.title("Residual plot")
plt.savefig("models/residuals.png", dpi=120, bbox_inches="tight")
```

**What healthy residuals look like:** a formless cloud centered on zero. Patterns
are diagnostic:

- A funnel (spread grows with the prediction) suggests non-constant variance.
- A curve suggests a missing nonlinear relationship (see the exercises in 9.10).
- Points drifting off at the extremes suggest the model extrapolates poorly.

This is the visual companion to "a high R² is not always enough" in 9.7.

---

