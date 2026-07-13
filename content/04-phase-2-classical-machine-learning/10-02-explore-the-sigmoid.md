---
kind: "kata"
id: "10-2"
number: "10.2"
title: "Explore the sigmoid"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "10"
chapter_title: "Logistic regression: spam versus ham"
---

```python
import numpy as np


def sigmoid(z: np.ndarray | float) -> np.ndarray:
    z = np.asarray(z, dtype=np.float64)
    return 1.0 / (1.0 + np.exp(-z))


for z in [-10, -2, 0, 2, 10]:
    print(z, sigmoid(z))
```

**Question:** What probability is produced when `z = 0`?

`0.5`.

**Question:** Does a 0.9 probability mean the event happens nine out of ten times for this exact individual?

Only if probabilities are well calibrated over comparable cases. Classification confidence and calibration must be evaluated.

---

