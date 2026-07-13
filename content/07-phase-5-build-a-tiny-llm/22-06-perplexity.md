---
kind: "kata"
id: "22-6"
number: "22.6"
title: "Perplexity"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

For average cross-entropy `L`:

\[
Perplexity = e^L
\]

```python
import math

validation_loss = 2.0
print(math.exp(validation_loss))
```

Perplexity can be interpreted loosely as the effective uncertainty among candidate tokens. Compare it only under compatible tokenization and evaluation conditions.

---

