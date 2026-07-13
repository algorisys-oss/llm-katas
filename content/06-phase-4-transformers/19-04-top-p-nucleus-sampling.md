---
kind: "kata"
id: "19-4"
number: "19.4"
title: "Top-P / nucleus sampling"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "19"
chapter_title: "Temperature, Top-K, and Top-P"
---

Keep the smallest high-probability token set whose cumulative probability reaches `p`.

This adapts candidate count to uncertainty.

```python
import numpy as np


def softmax_1d(logits: np.ndarray) -> np.ndarray:
    shifted = logits - np.max(logits)
    exp = np.exp(shifted)
    return exp / exp.sum()


def top_p_filter(logits: np.ndarray, p: float | None) -> np.ndarray:
    result = np.asarray(logits, dtype=np.float64).copy()
    if p is None:
        return result
    if not 0 < p <= 1:
        raise ValueError("p must be in (0, 1]")

    order = np.argsort(result)[::-1]
    sorted_logits = result[order]
    sorted_probabilities = softmax_1d(sorted_logits)
    cumulative = np.cumsum(sorted_probabilities)

    # Remove tokens after the cumulative probability first exceeds p,
    # while always keeping at least the highest-probability token.
    remove = cumulative > p
    remove[1:] = remove[:-1]
    remove[0] = False

    result[order[remove]] = -np.inf
    return result
```

---

