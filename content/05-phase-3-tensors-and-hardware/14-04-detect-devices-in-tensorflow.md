---
kind: "kata"
id: "14-4"
number: "14.4"
title: "Detect devices in TensorFlow"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "14"
chapter_title: "CPU vs GPU vs TPU"
---

```python
import tensorflow as tf

print("CPUs:", tf.config.list_physical_devices("CPU"))
print("GPUs:", tf.config.list_physical_devices("GPU"))
print("TPUs:", tf.config.list_logical_devices("TPU"))
```

---

