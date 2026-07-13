---
kind: "kata"
id: "13-8"
number: "13.8"
title: "Automatic differentiation"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "13"
chapter_title: "TensorFlow tensors: create, read, write, and reshape"
---

```python
import tensorflow as tf

x = tf.Variable(3.0)

with tf.GradientTape() as tape:
    y = x ** 2 + 2 * x + 1

gradient = tape.gradient(y, x)
print("y:", y.numpy())
print("dy/dx:", gradient.numpy())
```

Mathematically:

\[
y = x^2 + 2x + 1
\]

\[
\frac{dy}{dx} = 2x + 2
\]

At `x = 3`, the gradient is `8`.

---

