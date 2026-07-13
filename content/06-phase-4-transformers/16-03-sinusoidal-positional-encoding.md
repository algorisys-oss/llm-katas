---
kind: "kata"
id: "16-3"
number: "16.3"
title: "Sinusoidal positional encoding"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "16"
chapter_title: "Positional encoding"
---

The original Transformer used sine and cosine functions:

\[
PE(pos, 2i) = \sin\left(pos / 10000^{2i/d}\right)
\]

\[
PE(pos, 2i+1) = \cos\left(pos / 10000^{2i/d}\right)
\]

Implementation:

```python
import math
import torch


def sinusoidal_positions(length: int, d_model: int) -> torch.Tensor:
    if d_model % 2 != 0:
        raise ValueError("d_model must be even for this implementation")

    positions = torch.arange(length, dtype=torch.float32).unsqueeze(1)
    frequencies = torch.exp(
        torch.arange(0, d_model, 2, dtype=torch.float32)
        * (-math.log(10000.0) / d_model)
    )

    encoding = torch.zeros(length, d_model)
    encoding[:, 0::2] = torch.sin(positions * frequencies)
    encoding[:, 1::2] = torch.cos(positions * frequencies)
    return encoding


pe = sinusoidal_positions(length=6, d_model=8)
print(pe)
print(pe.shape)
```

Different dimensions oscillate at different frequencies, giving each position a structured signature.

---

