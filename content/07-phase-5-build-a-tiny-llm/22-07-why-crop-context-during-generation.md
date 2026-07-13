---
kind: "kata"
id: "22-7"
number: "22.7"
title: "Why crop context during generation?"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

```python
context = token_ids[:, -block_size:]
```

The position embedding table and attention model were configured for at most `block_size` positions. Earlier tokens fall out of the direct context window.

This illustrates a central LLM constraint: context is finite.

---

