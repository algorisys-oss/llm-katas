---
kind: "kata"
id: "8-3"
number: "8.3"
title: "Preprocessing pipelines"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "8"
chapter_title: "The scikit-learn workflow"
---

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

pipeline = Pipeline([
    ("scale", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000)),
])

pipeline.fit(X_train, y_train)
print(pipeline.score(X_test, y_test))
```

**Question:** Why is the pipeline safer than scaling before splitting?

During `fit`, the scaler learns only from training data. The same learned transformation is then applied to test data.

---

