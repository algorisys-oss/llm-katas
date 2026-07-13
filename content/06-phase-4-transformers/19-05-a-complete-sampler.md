---
kind: "kata"
id: "19-5"
number: "19.5"
title: "A complete sampler"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "19"
chapter_title: "Temperature, Top-K, and Top-P"
---

The controls from this chapter compose into one sampling pipeline:

```yappy
---
title: The sampling pipeline
layout: tree-down
vSpacing: 38
---
logits [rect] "logits (one score per token)" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 280, height: 46, textAlign: "center", verticalAlign: "middle" }
temp [rect] "divide by temperature" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 280, height: 46, textAlign: "center", verticalAlign: "middle" }
topk [rect] "top-k filter (keep k highest)" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 280, height: 46, textAlign: "center", verticalAlign: "middle" }
topp [rect] "top-p filter (nucleus mass p)" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 280, height: 46, textAlign: "center", verticalAlign: "middle" }
softmax [rect] "softmax to probabilities" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 280, height: 46, textAlign: "center", verticalAlign: "middle" }
sample [rect] "sample the next token" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 280, height: 46, textAlign: "center", verticalAlign: "middle" }
logits -> temp
temp -> topk
topk -> topp
topp -> softmax
softmax -> sample
```

```python
from __future__ import annotations

import numpy as np


def sample_token(
    logits: np.ndarray,
    *,
    temperature: float = 1.0,
    top_k: int | None = None,
    top_p: float | None = None,
    rng: np.random.Generator | None = None,
) -> int:
    if temperature <= 0:
        raise ValueError("temperature must be positive")

    rng = rng or np.random.default_rng()
    filtered = np.asarray(logits, dtype=np.float64) / temperature
    filtered = top_k_filter(filtered, top_k)
    filtered = top_p_filter(filtered, top_p)

    probabilities = softmax_1d(filtered)
    if not np.all(np.isfinite(probabilities)):
        raise ValueError("sampling produced invalid probabilities")

    return int(rng.choice(len(probabilities), p=probabilities))


rng = np.random.default_rng(42)
logits = np.array([4.0, 3.5, 1.0, 0.5, -1.0])

samples = [
    sample_token(
        logits,
        temperature=0.8,
        top_k=3,
        top_p=0.9,
        rng=rng,
    )
    for _ in range(20)
]

print(samples)
```

---

