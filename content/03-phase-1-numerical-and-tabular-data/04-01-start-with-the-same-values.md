---
kind: "kata"
id: "4-1"
number: "4.1"
title: "Start with the same values"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "4"
chapter_title: "Python list vs NumPy array vs tensor"
---

```python
python_list = [1, 2, 3, 4]
```

```python
import numpy as np
numpy_array = np.array([1, 2, 3, 4], dtype=np.float32)
```

```python
import torch
torch_tensor = torch.tensor([1, 2, 3, 4], dtype=torch.float32)
```

All three hold values. Their design goals differ.

---

