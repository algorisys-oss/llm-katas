---
kind: "kata"
id: "11-2"
number: "11.2"
title: "Decision trees"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "11"
chapter_title: "Other major classical ML algorithms"
---

A tree repeatedly splits the data on one feature threshold at a time:

```yappy
---
title: A decision tree splits the data
layout: tree-down
vSpacing: 46
hSpacing: 44
---
root [rect] "monthly_spend < 4000 ?" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 250, height: 66, textAlign: "center", verticalAlign: "middle" }
q1 [rect] "tickets > 3 ?" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 190, height: 66, textAlign: "center", verticalAlign: "middle" }
q2 [rect] "age < 35 ?" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 190, height: 66, textAlign: "center", verticalAlign: "middle" }
l1 [rect] "predict" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 140, height: 62, textAlign: "center", verticalAlign: "middle" }
l2 [rect] "predict" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 140, height: 62, textAlign: "center", verticalAlign: "middle" }
l3 [rect] "predict" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 140, height: 62, textAlign: "center", verticalAlign: "middle" }
l4 [rect] "predict" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 140, height: 62, textAlign: "center", verticalAlign: "middle" }
root -> q1 "yes"
root -> q2 "no"
q1 -> l1
q1 -> l2
q2 -> l3
q2 -> l4
```

Strengths:

- Captures nonlinear interactions.
- Handles thresholds naturally.
- Easy to inspect when small.

Weaknesses:

- Individual deep trees overfit.
- Small data changes can produce different trees.

### Build it step by step

**1. Fit a shallow tree.** Limiting `max_depth` keeps it from memorizing.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

data = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.25, random_state=42, stratify=data.target
)

tree = DecisionTreeClassifier(max_depth=3, random_state=42)
tree.fit(X_train, y_train)
print("test accuracy:", round(tree.score(X_test, y_test), 3))
```

**2. Read the tree.** Because it is small, you can print the exact rules it learned.

```python
from sklearn.tree import export_text

print(export_text(tree, feature_names=list(data.feature_names)))
```

**3. Watch it overfit.** Remove the depth limit and compare train vs. test — a deep
tree drives training accuracy to 1.0 but generalizes worse.

```python
deep = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)
print("deep train:", round(deep.score(X_train, y_train), 3),
      " deep test:", round(deep.score(X_test, y_test), 3))
```
