---
kind: "kata"
id: "14-5"
number: "14.5"
title: "Detect devices in PyTorch"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "14"
chapter_title: "CPU vs GPU vs TPU"
---

```python
import torch

if torch.cuda.is_available():
    device = torch.device("cuda")
elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
    device = torch.device("mps")
else:
    device = torch.device("cpu")

print(device)
```

---

