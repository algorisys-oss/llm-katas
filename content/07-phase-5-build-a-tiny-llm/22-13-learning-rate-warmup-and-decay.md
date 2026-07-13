---
kind: "kata"
id: "22-13"
number: "22.13"
title: "Learning-rate warmup and decay"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

The training loop (21.12) used a single constant learning rate for every step.
That works for a tiny run, but real training almost always **schedules** the
learning rate: a short linear *warmup* from near-zero (the freshly initialized
weights are fragile, and a large first step can wreck them), then a smooth
*cosine decay* toward zero so the model settles into a minimum instead of
bouncing around it.

The schedule is just a function of the step — no PyTorch required to understand
it:

```python
import math

def learning_rate(step, base_lr, warmup_steps, max_steps, min_lr=0.0):
    if step < warmup_steps:                                  # linear warmup
        return base_lr * (step + 1) / warmup_steps
    if step > max_steps:                                     # after the run
        return min_lr
    progress = (step - warmup_steps) / (max_steps - warmup_steps)
    cosine = 0.5 * (1.0 + math.cos(math.pi * progress))      # 1.0 -> 0.0
    return min_lr + (base_lr - min_lr) * cosine

for step in [0, 25, 50, 100, 500, 1000, 1500, 2000]:
    lr = learning_rate(step, base_lr=3e-4, warmup_steps=100, max_steps=2000)
    bar = "#" * round(lr / 3e-4 * 40)
    print(f"step {step:5d}  lr = {lr:.2e}  {bar}")
```

Watch the printed bars climb during the first 100 warmup steps, peak at
`base_lr`, then fall away as the cosine decays.

Wiring it into TinyLLM is one block at the top of the training loop, before
`model(x, y)` — set the rate on the optimizer for this step:

```text
lr = learning_rate(step, config.learning_rate, warmup_steps, config.max_steps)
for group in optimizer.param_groups:
    group["lr"] = lr
```

**Question:** Why warm up at all — why not start at the full learning rate?

<details>
<summary>Answer</summary>

At step 0 the weights are random and the loss gradients are large and noisy. A
full-size step in that regime can push the model into a bad region it never
recovers from. Warmup lets the optimizer's moment estimates (AdamW) stabilize on
small steps before the rate reaches full size.

</details>

---
