---
kind: "kata"
id: "23-1"
number: "23.1"
title: "Dense model"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "23"
chapter_title: "Dense versus Mixture-of-Experts models"
---

In a dense Transformer block, every token passes through the same FFN parameters.

```text
all tokens → FFN → outputs
```

If the FFN has 100 million parameters, all are available to every token and normally participate in each forward pass.

---

