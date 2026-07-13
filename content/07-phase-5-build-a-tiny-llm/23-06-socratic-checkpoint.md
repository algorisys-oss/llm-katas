---
kind: "kata"
id: "23-6"
number: "23.6"
title: "Socratic checkpoint"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "23"
chapter_title: "Dense versus Mixture-of-Experts models"
---

1. Why can MoE increase model capacity without proportional compute per token?
2. Why can it still be difficult to serve efficiently?
3. Does an “expert” necessarily correspond to a human-readable domain?

<details>
<summary>Answers</summary>

1. Only selected experts are active for each token.
2. Routing, communication, uneven load, memory placement, and batching are complex.
3. No. Specialization can be distributed and difficult to interpret.

</details>


