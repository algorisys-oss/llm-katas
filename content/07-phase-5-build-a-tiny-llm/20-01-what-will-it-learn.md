---
kind: "kata"
id: "20-1"
number: "20.1"
title: "What will it learn?"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "20"
chapter_title: "TinyLLM design before code"
---

Given a sequence:

```text
machine learnin
```

it predicts the next character:

```text
g
```

For a sequence of token IDs:

```text
x = [4, 8, 2, 9]
```

the targets are shifted:

```text
y = [8, 2, 9, 5]
```

At every position, the model predicts the next token.

---

