---
kind: "kata"
id: "14-7"
number: "14.7"
title: "Numeric precision"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "14"
chapter_title: "CPU vs GPU vs TPU"
---

Common formats:

- `float32`: standard training/inference precision.
- `float16` / `bfloat16`: lower memory use and higher accelerator throughput in suitable workflows.
- `int8` and lower: common in quantized inference.

Lower precision saves memory and compute but may affect accuracy or stability.

---

