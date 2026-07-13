---
kind: "kata"
id: "13-3"
number: "13.3"
title: "Tensor operations"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "13"
chapter_title: "TensorFlow tensors: create, read, write, and reshape"
---

```python
A = tf.constant([[1.0, 2.0], [3.0, 4.0]])
B = tf.constant([[10.0, 20.0], [30.0, 40.0]])

print(tf.add(A, B))
print(tf.multiply(A, B))
print(tf.matmul(A, B))
```

Again, elementwise multiplication and matrix multiplication are different operations.

---

