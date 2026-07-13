---
kind: "kata"
id: "12-4"
number: "12.4"
title: "Regularization"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "12"
chapter_title: "Validation, regularization, and leakage"
---

Regularization discourages overly large or complex parameter values.

### L2 / Ridge

\[
Loss_{total} = Loss_{data} + \lambda\sum_j w_j^2
\]

### L1 / Lasso

\[
Loss_{total} = Loss_{data} + \lambda\sum_j |w_j|
\]

L1 can drive some coefficients exactly to zero. L2 usually shrinks smoothly.

In scikit-learn logistic regression, `C` is inverse regularization strength:

- smaller `C` → stronger regularization,
- larger `C` → weaker regularization.

---

