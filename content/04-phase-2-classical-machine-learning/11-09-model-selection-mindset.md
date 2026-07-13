---
kind: "kata"
id: "11-9"
number: "11.9"
title: "Model-selection mindset"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "11"
chapter_title: "Other major classical ML algorithms"
---

Do not start from a favourite algorithm. Start from the problem, then compare
candidates fairly.

```yappy
---
title: Choosing a model
layout: tree-down
vSpacing: 30
---
problem [rect] "1. problem type (regression / classification / clustering)" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 360, height: 58, textAlign: "center", verticalAlign: "middle" }
size [rect] "2. dataset size" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 300, height: 56, textAlign: "center", verticalAlign: "middle" }
dtype [rect] "3. data type (tabular / text / image)" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 300, height: 56, textAlign: "center", verticalAlign: "middle" }
metric [rect] "4. metric that reflects the goal" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 300, height: 56, textAlign: "center", verticalAlign: "middle" }
interp [rect] "5. interpretability need" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 300, height: 56, textAlign: "center", verticalAlign: "middle" }
cost [rect] "6. latency / memory constraints" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 300, height: 56, textAlign: "center", verticalAlign: "middle" }
base [rect] "7. beat a trivial baseline" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 300, height: 56, textAlign: "center", verticalAlign: "middle" }
compare [rect] "compare candidates on ONE validation protocol" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 360, height: 58, textAlign: "center", verticalAlign: "middle" }
problem -> size
size -> dtype
dtype -> metric
metric -> interp
interp -> cost
cost -> base
base -> compare
```

### Build it step by step

**1. Run one fair comparison.** The same data, the same cross-validation, several
models — including a baseline. Whatever cannot beat the baseline is not worth its
complexity (8.5).

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier

X, y = load_iris(return_X_y=True)

candidates = {
    "baseline (most frequent)": DummyClassifier(strategy="most_frequent"),
    "logistic regression": LogisticRegression(max_iter=1000),
    "decision tree": DecisionTreeClassifier(random_state=42),
    "random forest": RandomForestClassifier(n_estimators=200, random_state=42),
    "k-nearest neighbors": KNeighborsClassifier(),
}

for name, model in candidates.items():
    s = cross_val_score(model, X, y, cv=5)
    print(f"{name:26s} {s.mean():.3f} +/- {s.std():.3f}")
```

The winner here is not the point — the *protocol* is. A number you can trust comes
from comparing every candidate the same way.
