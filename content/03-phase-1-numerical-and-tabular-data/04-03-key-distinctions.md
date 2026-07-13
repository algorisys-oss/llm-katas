---
kind: "kata"
id: "4-3"
number: "4.3"
title: "Key distinctions"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "4"
chapter_title: "Python list vs NumPy array vs tensor"
---

| Property | Python list | NumPy array | ML tensor |
|---|---|---|---|
| Mixed element types | Yes | Usually homogeneous | Homogeneous |
| Vectorized math | No | Yes | Yes |
| GPU support | No | Normally CPU | Often CPU/GPU/accelerators |
| Automatic gradients | No | No | Often yes |
| Main use | General collection | Numerical computing | Differentiable ML computation |

A tensor in ML practice is commonly a typed multidimensional array with device and gradient behavior.

---

