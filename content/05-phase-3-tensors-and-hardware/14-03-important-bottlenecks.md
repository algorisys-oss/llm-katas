---
kind: "kata"
id: "14-3"
number: "14.3"
title: "Important bottlenecks"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "14"
chapter_title: "CPU vs GPU vs TPU"
---

Compute is only part of performance.

Also consider:

- Memory capacity
- Memory bandwidth
- Data transfer between CPU and accelerator
- Kernel launch overhead
- Batch size
- Numeric precision
- Model architecture
- Software support

A tiny operation can be slower on a GPU because transfer and launch overhead dominate.

---

