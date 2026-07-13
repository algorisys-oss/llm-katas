---
kind: "kata"
id: "9-1"
number: "9.1"
title: "The question linear regression asks"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "9"
chapter_title: "Linear regression: build a numeric predictor"
---

Suppose advertising spend and sales appear related.

| Advertising spend | Sales |
|---:|---:|
| 1 | 3 |
| 2 | 5 |
| 3 | 7 |
| 4 | 9 |

**Question:** Can one straight line summarize the relationship?

A line is:

\[
\hat{y} = wx + b
\]

Here:

- `w` is the slope.
- `b` is the intercept.
- `x` is the feature.
- `ŷ` is the prediction.

For the table above, `w = 2` and `b = 1` fit exactly.

---

