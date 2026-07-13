---
kind: "kata"
id: "21-10"
number: "21.10"
title: "Device and evaluation"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

Two module-level helpers (back at the left margin — no longer inside the class).
`choose_device` prefers an accelerator (chapter 14); `estimate_loss` averages the
loss over several batches with dropout disabled and gradients off (22.4).

```python
def choose_device() -> torch.device:
    if torch.cuda.is_available():
        return torch.device("cuda")
    if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


@torch.no_grad()
def estimate_loss(
    model: TinyLLM,
    dataset: TextDataset,
    config: Config,
    device: torch.device,
) -> dict[str, float]:
    model.eval()
    result: dict[str, float] = {}

    for split in ("train", "validation"):
        losses = []
        for _ in range(config.eval_batches):
            x, y = dataset.batch(
                split,
                config.batch_size,
                config.block_size,
                device,
            )
            _, loss = model(x, y)
            assert loss is not None
            losses.append(loss.item())
        result[split] = sum(losses) / len(losses)

    model.train()
    return result
```

`estimate_loss` sets `eval()` before measuring and `train()` after, so dropout
never distorts the reported numbers.
