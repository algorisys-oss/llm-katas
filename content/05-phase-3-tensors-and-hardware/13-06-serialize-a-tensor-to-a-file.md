---
kind: "kata"
id: "13-6"
number: "13.6"
title: "Serialize a tensor to a file"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "13"
chapter_title: "TensorFlow tensors: create, read, write, and reshape"
---

```python
from pathlib import Path
import tensorflow as tf

Path("data").mkdir(exist_ok=True)

original = tf.constant([
    [1.5, 2.5],
    [3.5, 4.5],
], dtype=tf.float32)

serialized = tf.io.serialize_tensor(original)
tf.io.write_file("data/tensor.bin", serialized)

raw = tf.io.read_file("data/tensor.bin")
restored = tf.io.parse_tensor(raw, out_type=tf.float32)
restored = tf.ensure_shape(restored, (2, 2))

print(restored)
```

**Question:** Why provide `out_type` while parsing?

Raw serialized bytes do not give the Python call enough static type information for the desired result; the expected dtype must be declared.

---

