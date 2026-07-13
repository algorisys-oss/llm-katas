---
kind: "kata"
id: "13-2"
number: "13.2"
title: "Immutable tensor versus variable"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "13"
chapter_title: "TensorFlow tensors: create, read, write, and reshape"
---

```python
x = tf.constant([1.0, 2.0, 3.0])
weight = tf.Variable([1.0, 2.0, 3.0])

weight.assign_add([0.1, 0.1, 0.1])
print(weight)
```

- `tf.Tensor` values are immutable.
- `tf.Variable` represents mutable state such as trainable weights.

---

