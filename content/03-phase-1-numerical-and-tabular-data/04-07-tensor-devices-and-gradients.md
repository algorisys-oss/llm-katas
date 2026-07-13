---
kind: "kata"
id: "4-7"
number: "4.7"
title: "Tensor devices and gradients"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "4"
chapter_title: "Python list vs NumPy array vs tensor"
---

```python
import torch

x = torch.tensor([1.0, 2.0, 3.0], requires_grad=True)
y = (x ** 2).sum()
y.backward()

print("y:", y.item())
print("gradient:", x.grad)
```

Mathematically:

\[
y = x_1^2 + x_2^2 + x_3^2
\]

Therefore:

\[
\frac{\partial y}{\partial x_i} = 2x_i
\]

Expected gradient:

```text
[2, 4, 6]
```

**Question:** Why does ML need gradients?

Because training algorithms use gradients to determine how parameters should change to reduce loss.

---

