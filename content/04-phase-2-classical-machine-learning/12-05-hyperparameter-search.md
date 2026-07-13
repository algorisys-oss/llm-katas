---
kind: "kata"
id: "12-5"
number: "12.5"
title: "Hyperparameter search"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "12"
chapter_title: "Validation, regularization, and leakage"
---

```python
from sklearn.model_selection import GridSearchCV

search = GridSearchCV(
    estimator=pipeline,
    param_grid={
        "model__C": [0.01, 0.1, 1.0, 10.0],
    },
    scoring="f1_macro",
    cv=5,
    n_jobs=-1,
)

search.fit(X_train, y_train)
print(search.best_params_)
print(search.best_score_)
```

The parameter name uses `step__parameter` syntax.

---

