---
kind: "kata"
id: "23-5"
number: "23.5"
title: "Dense versus MoE trade-offs"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "23"
chapter_title: "Dense versus Mixture-of-Experts models"
---

| Dimension | Dense | MoE |
|---|---|---|
| Active parameters/token | Most/all layer parameters | Selected experts |
| Implementation | Simpler | More complex |
| Communication | Lower | Can be high across devices |
| Load balancing | Not applicable | Critical |
| Serving predictability | Simpler | Routing complicates it |
| Total parameter scale | Directly tied to active compute | Can exceed active compute substantially |

The important distinction is:

> **Total parameters are not the same as active parameters per token.**

---

