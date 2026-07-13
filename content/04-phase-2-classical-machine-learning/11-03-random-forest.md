---
kind: "kata"
id: "11-3"
number: "11.3"
title: "Random forest"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "11"
chapter_title: "Other major classical ML algorithms"
---

Train many trees on varied samples/features and aggregate their predictions.

```yappy
---
title: Random forest = many trees, then vote
layout: tree-down
vSpacing: 46
hSpacing: 40
---
data [rect] "training data" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 220, height: 64, textAlign: "center", verticalAlign: "middle" }
t1 [rect] "tree 1 (random rows + features)" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 250, height: 68, textAlign: "center", verticalAlign: "middle" }
t2 [rect] "tree 2 (random rows + features)" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 250, height: 68, textAlign: "center", verticalAlign: "middle" }
t3 [rect] "tree N (random rows + features)" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 250, height: 68, textAlign: "center", verticalAlign: "middle" }
agg [rect] "aggregate: majority vote / average" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 300, height: 64, textAlign: "center", verticalAlign: "middle" }
pred [rect] "prediction" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 180, height: 64, textAlign: "center", verticalAlign: "middle" }
data -> t1
data -> t2
data -> t3
t1 -> agg
t2 -> agg
t3 -> agg
agg -> pred
```

**Question:** Why can many unstable trees create a stable model?

Their errors are partly uncorrelated, so averaging cancels the noise and reduces
variance.

### Build it step by step

**1. Compare a single tree to a forest** under the same cross-validation protocol.
Notice the forest's smaller spread (±) — that is the variance reduction.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

X, y = load_iris(return_X_y=True)

for name, model in [
    ("single tree", DecisionTreeClassifier(random_state=42)),
    ("random forest", RandomForestClassifier(n_estimators=200, random_state=42)),
]:
    s = cross_val_score(model, X, y, cv=5)
    print(f"{name:14s} cv accuracy = {s.mean():.3f} +/- {s.std():.3f}")
```

**2. Inspect which features mattered.** Averaging over trees gives stable importances.

```python
forest = RandomForestClassifier(n_estimators=200, random_state=42).fit(X, y)
names = load_iris().feature_names
for imp, name in sorted(zip(forest.feature_importances_, names), reverse=True):
    print(f"{imp:.3f}  {name}")
```
