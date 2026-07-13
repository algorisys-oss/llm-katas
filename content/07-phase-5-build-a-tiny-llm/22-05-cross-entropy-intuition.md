---
kind: "kata"
id: "22-5"
number: "22.5"
title: "Cross-entropy intuition"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

For one position, the model produces a probability distribution over vocabulary tokens.

If the correct token receives probability `p`, its negative log-likelihood is:

\[
L = -\log p
\]

Examples:

| Correct-token probability | Loss |
|---:|---:|
| 0.9 | about 0.105 |
| 0.5 | about 0.693 |
| 0.1 | about 2.303 |

Confidently wrong predictions are penalized strongly.

---

