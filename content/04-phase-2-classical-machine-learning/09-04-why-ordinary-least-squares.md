---
kind: "kata"
id: "9-4"
number: "9.4"
title: "Why ordinary least squares?"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "9"
chapter_title: "Linear regression: build a numeric predictor"
---

Residual for sample `i`:

\[
e_i = y_i - \hat{y}_i
\]

Residual sum of squares:

\[
RSS = \sum_i (y_i - \hat{y}_i)^2
\]

The fitted line chooses parameters that minimize this quantity.

**Question:** Why not minimize absolute error instead?

You can. That gives a different objective with different robustness and optimization properties. Squared error has convenient mathematics and strongly penalizes large errors.

---

