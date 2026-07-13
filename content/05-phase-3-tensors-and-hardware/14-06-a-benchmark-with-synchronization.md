---
kind: "kata"
id: "14-6"
number: "14.6"
title: "A benchmark with synchronization"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "14"
chapter_title: "CPU vs GPU vs TPU"
---

```python
import time
import torch


def synchronize(device: torch.device) -> None:
    if device.type == "cuda":
        torch.cuda.synchronize()


def benchmark(device: torch.device, size: int = 2000) -> float:
    a = torch.randn(size, size, device=device)
    b = torch.randn(size, size, device=device)

    # Warm-up
    _ = a @ b
    synchronize(device)

    start = time.perf_counter()
    _ = a @ b
    synchronize(device)
    return time.perf_counter() - start


cpu_time = benchmark(torch.device("cpu"), size=1000)
print("CPU:", cpu_time)

if torch.cuda.is_available():
    gpu_time = benchmark(torch.device("cuda"), size=1000)
    print("GPU:", gpu_time)
```

**Question:** Why synchronize CUDA before stopping the timer?

GPU operations are often asynchronous. Without synchronization, the CPU timer may stop before the GPU finishes.

---

