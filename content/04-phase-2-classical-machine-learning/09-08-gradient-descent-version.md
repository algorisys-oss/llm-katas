---
kind: "kata"
id: "9-8"
number: "9.8"
title: "Gradient descent version"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "9"
chapter_title: "Linear regression: build a numeric predictor"
---

Closed-form solutions are not practical for every model. Gradient descent teaches the training pattern used in neural networks.

```python
import numpy as np

rng = np.random.default_rng(42)
x = np.linspace(0, 10, 100)
y = 3.0 * x + 2.0 + rng.normal(0, 1.0, size=x.shape)

w = 0.0
b = 0.0
learning_rate = 0.01
n = len(x)

for step in range(2000):
    predictions = w * x + b
    errors = predictions - y
    loss = np.mean(errors ** 2)

    dw = (2 / n) * np.sum(errors * x)
    db = (2 / n) * np.sum(errors)

    w -= learning_rate * dw
    b -= learning_rate * db

    if step % 200 == 0:
        print(f"step={step:4d} loss={loss:.4f} w={w:.3f} b={b:.3f}")

print("final:", w, b)
```

### Socratic reasoning

**Question:** Why subtract the gradient?

The gradient points in the direction of fastest local increase. Moving in the opposite direction should locally reduce the loss.

**Question:** What happens if the learning rate is too large?

The updates can overshoot, oscillate, or diverge.

**Question:** What happens if it is too small?

Training may be stable but unnecessarily slow.

---

