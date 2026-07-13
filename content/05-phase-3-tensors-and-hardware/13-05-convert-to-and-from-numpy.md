---
kind: "kata"
id: "13-5"
number: "13.5"
title: "Convert to and from NumPy"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "13"
chapter_title: "TensorFlow tensors: create, read, write, and reshape"
---

```python
import numpy as np
import tensorflow as tf

array = np.array([1, 2, 3], dtype=np.float32)
tensor = tf.convert_to_tensor(array)
back_to_numpy = tensor.numpy()

print(type(tensor))
print(type(back_to_numpy))
```

Be aware that device transfers may occur when converting accelerator tensors to NumPy.

---

