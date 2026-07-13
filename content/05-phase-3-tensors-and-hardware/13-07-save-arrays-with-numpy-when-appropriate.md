---
kind: "kata"
id: "13-7"
number: "13.7"
title: "Save arrays with NumPy when appropriate"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "13"
chapter_title: "TensorFlow tensors: create, read, write, and reshape"
---

For simple local arrays:

```python
import numpy as np

x = np.array([[1, 2], [3, 4]], dtype=np.float32)
np.save("data/array.npy", x)
restored = np.load("data/array.npy")
```

Choose formats based on interoperability, metadata, scale, security, and deployment needs.

---

