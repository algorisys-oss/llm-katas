---
kind: "kata"
id: "22-9"
number: "22.9"
title: "Plot the loss curve"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

The training loop already prints train and validation loss at every
`eval_interval`. Collecting those numbers into lists lets you *see* the shapes
described in the next section instead of reading them from a stream of text.

The loop evaluates and prints inside the `if step % config.eval_interval == 0`
block. Capture the values there:

```python
history_steps: list[int] = []
history_train: list[float] = []
history_validation: list[float] = []

# inside the training loop, replacing the print with:
if step % config.eval_interval == 0:
    losses = estimate_loss(model, dataset, config, device)
    history_steps.append(step)
    history_train.append(losses["train"])
    history_validation.append(losses["validation"])
    print(
        f"step={step:5d} "
        f"train={losses['train']:.4f} "
        f"validation={losses['validation']:.4f}"
    )
```

After training, plot the two curves together:

```python
import matplotlib.pyplot as plt

plt.plot(history_steps, history_train, label="train")
plt.plot(history_steps, history_validation, label="validation")
plt.xlabel("step")
plt.ylabel("cross-entropy loss")
plt.legend()
plt.title("TinyLLM training curve")
plt.savefig("models/loss_curve.png", dpi=120, bbox_inches="tight")
```

**Read the picture, not just the final number:**

- Both curves falling and close together: healthy training.
- Training falls while validation flattens or rises: overfitting (see the next
  section).
- Both curves stuck high and flat: underfitting, learning rate, or data problems.

The plot makes the difference between "low loss" and "generalizing" visible at a
glance. This is the same over/underfitting story from chapter 3, now measured on
your own model.

---

