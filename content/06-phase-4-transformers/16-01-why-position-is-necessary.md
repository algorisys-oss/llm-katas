---
kind: "kata"
id: "16-1"
number: "16.1"
title: "Why position is necessary"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "16"
chapter_title: "Positional encoding"
---

Self-attention examines relationships between tokens. Without positional information, the token collection alone does not distinguish:

```text
"dog bites man"
"man bites dog"
```

The same token identities appear, but order changes meaning.

---

