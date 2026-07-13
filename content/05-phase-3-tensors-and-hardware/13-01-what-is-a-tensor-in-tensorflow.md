---
kind: "kata"
id: "13-1"
number: "13.1"
title: "What is a tensor in TensorFlow?"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "13"
chapter_title: "TensorFlow tensors: create, read, write, and reshape"
---

A TensorFlow tensor is a typed multidimensional array. Unlike a NumPy array, a tensor can participate in a computation graph and accelerator execution.

```python
import tensorflow as tf

scalar = tf.constant(7)
vector = tf.constant([1.0, 2.0, 3.0])
matrix = tf.constant([
    [1.0, 2.0],
    [3.0, 4.0],
])

print(scalar.shape)
print(vector.shape)
print(matrix.shape)
print(matrix.dtype)
```

---

