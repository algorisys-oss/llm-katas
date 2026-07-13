---
kind: "kata"
id: "11-5"
number: "11.5"
title: "Support vector machine"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "11"
chapter_title: "Other major classical ML algorithms"
---

The classifier seeks the boundary with the **widest margin** between classes.
Kernels let that boundary be nonlinear in the original features.

```yappy
---
title: SVM pipeline (scale, then maximize the margin)
layout: tree-down
vSpacing: 44
---
x [rect] "features" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 200, height: 62, textAlign: "center", verticalAlign: "middle" }
scale [rect] "StandardScaler (SVMs need scaled features)" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 320, height: 64, textAlign: "center", verticalAlign: "middle" }
svc [rect] "SVC: widest margin between classes (kernel for nonlinear)" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 340, height: 72, textAlign: "center", verticalAlign: "middle" }
pred [rect] "prediction" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 180, height: 62, textAlign: "center", verticalAlign: "middle" }
x -> scale
scale -> svc
svc -> pred
```

Important considerations:

- Feature scaling
- Kernel selection
- `C` regularization
- Dataset size

### Build it step by step

**1. Always scale, then fit.** A `Pipeline` keeps the scaler train-fitted and applied
consistently (8.3).

```python
from sklearn.datasets import make_classification
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

X, y = make_classification(
    n_samples=400, n_features=10, n_informative=6, random_state=42
)

model = make_pipeline(StandardScaler(), SVC(kernel="rbf", C=1.0))
s = cross_val_score(model, X, y, cv=5)
print(f"rbf SVC  cv accuracy = {s.mean():.3f} +/- {s.std():.3f}")
```

**2. Feel the effect of `C`.** Small `C` = wider margin, more tolerant of errors
(more regularization); large `C` = fits the training data harder.

```python
for C in (0.1, 1.0, 10.0, 100.0):
    model = make_pipeline(StandardScaler(), SVC(kernel="rbf", C=C))
    s = cross_val_score(model, X, y, cv=5)
    print(f"C={C:6.1f}  cv accuracy = {s.mean():.3f}")
```
