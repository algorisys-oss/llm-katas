---
kind: "kata"
id: "8-1"
number: "8.1"
title: "The common estimator interface"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "8"
chapter_title: "The scikit-learn workflow"
---

Most scikit-learn estimators follow:

```python
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

Transformers follow:

```python
transformer.fit(X_train)
X_train_transformed = transformer.transform(X_train)
X_test_transformed = transformer.transform(X_test)
```

Some provide:

```python
transformer.fit_transform(X_train)
```

---

