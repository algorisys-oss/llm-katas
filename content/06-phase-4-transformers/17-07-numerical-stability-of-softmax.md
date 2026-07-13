---
kind: "kata"
id: "17-7"
number: "17.7"
title: "Numerical stability of softmax"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "17"
chapter_title: "Queries, keys, values, and attention"
---

Naive softmax can overflow for large values. Compare the two forms on large logits:

```python
import numpy as np

x = np.array([1000.0, 1001.0, 1002.0])

naive = np.exp(x) / np.exp(x).sum()          # exp(1000+) overflows to inf
shifted = x - x.max()
stable = np.exp(shifted) / np.exp(shifted).sum()

print("naive: ", naive)                       # [nan nan nan]
print("stable:", stable)                       # correct probabilities
```

Subtracting the maximum does not change the final ratios:

\[
\frac{e^{x_i-c}}{\sum_j e^{x_j-c}}
=
\frac{e^{x_i}}{\sum_j e^{x_j}}
\]

but keeps exponentials manageable.

---

