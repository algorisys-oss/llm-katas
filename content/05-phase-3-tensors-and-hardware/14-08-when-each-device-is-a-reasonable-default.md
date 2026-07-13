---
kind: "kata"
id: "14-8"
number: "14.8"
title: "When each device is a reasonable default"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "14"
chapter_title: "CPU vs GPU vs TPU"
---

### CPU

- Learning and debugging
- Small tabular models
- Data preprocessing
- Small local inference
- Environments without accelerator support

### GPU

- Neural-network training
- Large matrix operations
- Image/video workloads
- Batched LLM inference

### TPU

- Large tensor workloads in a compatible stack
- Distributed training designed for TPU topology
- Workloads already integrated with the relevant cloud/runtime

Do not choose hardware by brand prestige. Benchmark the real workload.


