---
kind: "kata"
id: "8-2"
number: "8.2"
title: "A first classification example"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "8"
chapter_title: "The scikit-learn workflow"
---

```python
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

X, y = load_iris(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y,
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
predictions = model.predict(X_test)

print("accuracy:", accuracy_score(y_test, predictions))
```

### Questions

1. Why set `random_state`?
2. Why use `stratify=y`?
3. Why is accuracy not always enough?

<details>
<summary>Answers</summary>

1. To make the split repeatable.
2. To approximately preserve class proportions in both splits.
3. Accuracy can hide poor minority-class performance, especially with imbalanced data.

</details>

---

