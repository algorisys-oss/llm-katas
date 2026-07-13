---
kind: "kata"
id: "11-4"
number: "11.4"
title: "Gradient boosting"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "11"
chapter_title: "Other major classical ML algorithms"
---

Build models sequentially, each one focusing on the errors left by the ensemble so
far. Where a random forest builds trees **independently**, boosting builds them **in
a chain**.

```yappy
---
title: Gradient boosting fits the residuals, in sequence
layout: tree-down
vSpacing: 38
---
data [rect] "training data" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 240, height: 60, textAlign: "center", verticalAlign: "middle" }
m1 [rect] "tree 1: predict the target" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 280, height: 60, textAlign: "center", verticalAlign: "middle" }
r1 [rect] "residuals (what is still wrong)" { backgroundColor: "#fdeede", strokeColor: "#b26a00", width: 280, height: 60, textAlign: "center", verticalAlign: "middle" }
m2 [rect] "tree 2: predict those residuals" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 280, height: 60, textAlign: "center", verticalAlign: "middle" }
r2 [rect] "residuals (smaller)" { backgroundColor: "#fdeede", strokeColor: "#b26a00", width: 280, height: 60, textAlign: "center", verticalAlign: "middle" }
m3 [rect] "tree 3, 4, ... N" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 280, height: 60, textAlign: "center", verticalAlign: "middle" }
total [rect] "prediction = sum of all trees" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 280, height: 60, textAlign: "center", verticalAlign: "middle" }
data -> m1
m1 -> r1
r1 -> m2
m2 -> r2
r2 -> m3
m3 -> total
```

It is often strong for tabular data but requires careful validation and tuning.

### Build it step by step

**1. Add stages and watch accuracy climb, then plateau.** Each stage corrects the
previous ones; too many can start to overfit.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score
from sklearn.ensemble import GradientBoostingClassifier

X, y = load_iris(return_X_y=True)

for n in (10, 50, 200):
    model = GradientBoostingClassifier(n_estimators=n, learning_rate=0.1, random_state=42)
    s = cross_val_score(model, X, y, cv=5)
    print(f"n_estimators={n:3d}  cv accuracy = {s.mean():.3f}")
```

**2. The learning rate matters too.** Smaller steps need more trees but often
generalize better — the classic rate/estimators trade-off.

```python
for lr in (0.01, 0.1, 0.5):
    model = GradientBoostingClassifier(n_estimators=100, learning_rate=lr, random_state=42)
    s = cross_val_score(model, X, y, cv=5)
    print(f"learning_rate={lr:<4}  cv accuracy = {s.mean():.3f}")
```
