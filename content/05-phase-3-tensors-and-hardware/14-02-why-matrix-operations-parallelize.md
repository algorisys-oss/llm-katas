---
kind: "kata"
id: "14-2"
number: "14.2"
title: "Why matrix operations parallelize"
phase_id: "phase-3-tensors-and-hardware"
phase_title: "Phase 3 — Tensors and hardware"
chapter: "14"
chapter_title: "CPU vs GPU vs TPU"
---

For matrix multiplication, many output cells can be computed concurrently:

\[
C_{ij} = \sum_k A_{ik}B_{kj}
\]

Large neural networks repeatedly perform matrix multiplications. Accelerators can execute many multiply-accumulate operations in parallel.

---

