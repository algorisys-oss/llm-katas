---
kind: "kata"
id: "22-4"
number: "22.4"
title: "Read the training loop Socratically"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

### Question 1

Why call:

```python
optimizer.zero_grad(set_to_none=True)
```

PyTorch accumulates gradients by default. Without clearing them, every batch's gradient is added to previous gradients.

### Question 2

Why call `loss.backward()` before `optimizer.step()`?

- `backward()` computes gradients.
- `step()` changes parameters using those gradients.

### Question 3

Why use gradient clipping?

It limits gradient norm, reducing the impact of occasional very large updates. It is a stabilizer, not a cure for every training problem.

### Question 4

Why evaluate with dropout disabled?

Dropout is stochastic regularization used during training. Evaluation should reflect the deterministic inference network.

---

