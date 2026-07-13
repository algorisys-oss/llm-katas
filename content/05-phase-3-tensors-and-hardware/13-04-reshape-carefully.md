---
kind: "kata"
id: "13-4"
number: "13.4"
title: "Reshape carefully"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "13"
chapter_title: "TensorFlow tensors: create, read, write, and reshape"
---

```python
x = tf.range(12)
print(tf.reshape(x, (3, 4)))
```

A reshape changes interpretation, not element count.

```python
images = tf.zeros((32, 224, 224, 3))
print("batch, height, width, channels:", images.shape)
```

---

