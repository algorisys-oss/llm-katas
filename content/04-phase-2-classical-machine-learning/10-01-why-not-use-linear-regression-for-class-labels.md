---
kind: "kata"
id: "10-1"
number: "10.1"
title: "Why not use linear regression for class labels?"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "10"
chapter_title: "Logistic regression: spam versus ham"
---

Suppose classes are:

```text
ham  = 0
spam = 1
```

A linear model can output `-2.4` or `3.7`, which are not probabilities.

Logistic regression computes a linear score:

\[
z = w^Tx + b
\]

and maps it through the sigmoid:

\[
\sigma(z) = \frac{1}{1 + e^{-z}}
\]

The result lies between 0 and 1.

---

