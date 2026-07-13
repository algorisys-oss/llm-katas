---
kind: "kata"
id: "11-1"
number: "11.1"
title: "k-nearest neighbors"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "11"
chapter_title: "Other major classical ML algorithms"
---

Prediction depends on nearby training examples — there is no model to fit, just the
stored data and a distance.

```yappy
---
title: k-nearest neighbors
layout: tree-down
vSpacing: 42
---
new [rect] "new point to classify" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 260, height: 64, textAlign: "center", verticalAlign: "middle" }
dist [rect] "measure distance to every training point" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 310, height: 64, textAlign: "center", verticalAlign: "middle" }
pick [rect] "keep the k nearest neighbors" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 260, height: 64, textAlign: "center", verticalAlign: "middle" }
vote [rect] "take the majority class among them" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 310, height: 64, textAlign: "center", verticalAlign: "middle" }
label [rect] "predicted label" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 200, height: 64, textAlign: "center", verticalAlign: "middle" }
new -> dist
dist -> pick
pick -> vote
vote -> label
```

Questions to ask:

- How is distance measured?
- Are features scaled?
- What value of `k` balances noise and smoothness?
- Is inference too expensive for the dataset size?

### Build it step by step

**1. Load data and scale it.** Distances dominate kNN, so features must share a
scale (5.7) — otherwise a wide-range column drowns out the others.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

scaler = StandardScaler().fit(X_train)
X_train_s = scaler.transform(X_train)
X_test_s = scaler.transform(X_test)
print("train:", X_train_s.shape, " test:", X_test_s.shape)
```

**2. Fit and compare values of `k`.** Small `k` is noisy; large `k` oversmooths.

```python
from sklearn.neighbors import KNeighborsClassifier

for k in (1, 5, 15, 31):
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train_s, y_train)
    print(f"k={k:2d}  test accuracy = {model.score(X_test_s, y_test):.3f}")
```

Change the values and predict the direction: what should happen to accuracy as `k`
approaches the training-set size?
