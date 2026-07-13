---
kind: "kata"
id: "11-7"
number: "11.7"
title: "K-means clustering"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "11"
chapter_title: "Other major classical ML algorithms"
---

An unsupervised algorithm (7.2): no labels, just group points that are close.

```yappy
---
title: k-means iterates until the centroids stop moving
layout: tree-down
vSpacing: 44
hSpacing: 44
---
init [rect] "pick k initial centroids" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 240, height: 62, textAlign: "center", verticalAlign: "middle" }
assign [rect] "assign each point to its nearest centroid" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 320, height: 62, textAlign: "center", verticalAlign: "middle" }
update [rect] "move each centroid to its points' mean" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 320, height: 62, textAlign: "center", verticalAlign: "middle" }
check [rect] "did the centroids move ?" { backgroundColor: "#fdeede", strokeColor: "#b26a00", width: 240, height: 62, textAlign: "center", verticalAlign: "middle" }
done [rect] "clusters" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 160, height: 62, textAlign: "center", verticalAlign: "middle" }
init -> assign
assign -> update
update -> check
check -> assign "yes"
check -> done "no"
```

Questions:

- Is Euclidean distance meaningful?
- Are features scaled?
- Is `k` known?
- Are clusters roughly compact and spherical?

### Build it step by step

**1. Cluster and read the diagnostics.** `inertia_` is the within-cluster spread the
algorithm minimizes.

```python
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans

X, _ = make_blobs(n_samples=300, centers=4, cluster_std=0.80, random_state=42)

km = KMeans(n_clusters=4, n_init=10, random_state=42).fit(X)
print("inertia:", round(km.inertia_, 1))
print("centroids:\n", km.cluster_centers_.round(2))
```

**2. See the clusters and their centroids.** The plot renders below the cell.

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(5, 4))
plt.scatter(X[:, 0], X[:, 1], c=km.labels_, cmap="viridis", s=14)
plt.scatter(km.cluster_centers_[:, 0], km.cluster_centers_[:, 1],
            c="red", marker="X", s=140, edgecolor="black")
plt.title("k-means clusters")
```

**3. How many clusters? The elbow.** Inertia always drops as `k` grows; look for the
bend where extra clusters stop helping much.

```python
for k in range(1, 7):
    inertia = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X).inertia_
    print(f"k={k}  inertia={inertia:8.1f}")
```
