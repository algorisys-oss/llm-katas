---
kind: "kata"
id: "19-2"
number: "19.2"
title: "Temperature"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "19"
chapter_title: "Temperature, Top-K, and Top-P"
---

\[
P_i = softmax(z_i / T)
\]

- `T < 1`: sharper, more deterministic.
- `T = 1`: unchanged scale.
- `T > 1`: flatter, more diverse.

Temperature must be positive.

```python
import numpy as np


def probabilities_with_temperature(
    logits: np.ndarray,
    temperature: float,
) -> np.ndarray:
    if temperature <= 0:
        raise ValueError("temperature must be positive")

    scaled = np.asarray(logits, dtype=np.float64) / temperature
    scaled -= scaled.max()
    exp = np.exp(scaled)
    return exp / exp.sum()


logits = np.array([4.0, 3.5, 1.0])
for temperature in [0.3, 1.0, 2.0]:
    print(temperature, probabilities_with_temperature(logits, temperature))
```

**Question:** Does lower temperature make the model more knowledgeable?

No. It only changes sampling from the model's existing distribution.

---

