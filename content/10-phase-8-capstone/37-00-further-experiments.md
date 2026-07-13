---
kind: "chapter"
id: "ch-37"
number: "37"
title: "Further experiments"
phase_id: "phase-8-capstone"
phase_title: "Phase 8 — Capstone"
---

1. Subword tokenization is now a core kata (§22.12) — take it further by training a
   full BPE vocabulary with `tiktoken` or SentencePiece and retraining TinyLLM on it.
2. Learning-rate warmup and decay is now a core kata (§22.13) — compare its loss
   curve against the constant-rate baseline, and try a one-cycle schedule.
3. Plot train/validation loss.
4. Add KV caching to TinyLLM generation.
5. Compare learned and sinusoidal positions.
6. Visualize attention matrices.
7. Add model quantization for local inference.
8. Build a retrieval system over your notes.
9. Expose safe study tools through MCP.
10. Wrap a specialist agent with the official A2A SDK.
11. Extend the minimal evaluation harness (§22.14) to also score a *hosted* model on
    the same fixed prompts, so local and hosted models get one comparable score card.
12. Measure latency, memory, and quality rather than relying on impressions.

---

