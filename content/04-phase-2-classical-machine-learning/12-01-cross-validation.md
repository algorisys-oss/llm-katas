---
kind: "kata"
id: "12-1"
number: "12.1"
title: "Cross-validation"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "12"
chapter_title: "Validation, regularization, and leakage"
---

In `k`-fold cross-validation:

1. Split data into `k` folds.
2. Train on `k-1` folds.
3. Validate on the remaining fold.
4. Rotate the validation fold.
5. Aggregate scores.

```python
from sklearn.model_selection import cross_val_score

scores = cross_val_score(
    pipeline,
    X,
    y,
    cv=5,
    scoring="accuracy",
)

print(scores)
print(scores.mean(), scores.std())
```

**Question:** Does cross-validation remove the need for a final test set?

No. Cross-validation helps model selection. A final untouched test set remains useful for an honest final estimate.

---

