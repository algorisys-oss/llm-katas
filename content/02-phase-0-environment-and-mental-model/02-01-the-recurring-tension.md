---
kind: "kata"
id: "2-1"
number: "2.1"
title: "The recurring tension"
phase_id: "phase-0-environment-and-mental-model"
phase_title: "Phase 0 — Environment and mental model"
chapter: "2"
chapter_title: "A compact history of AI"
---

**Question:** Should intelligence be created by writing rules, or by learning patterns from data?

AI history repeatedly moves between these approaches.

### Era 1 — Symbolic AI

Humans wrote explicit rules:

```text
IF fever AND rash THEN consider_condition_X
```

Strengths:

- Rules can be inspected.
- Behavior is predictable within the encoded domain.

Weaknesses:

- The real world contains too many exceptions.
- Knowledge acquisition becomes a bottleneck.

### Era 2 — Statistical machine learning

Instead of writing every rule, we choose a model family and estimate parameters from examples.

Examples:

- Linear regression
- Logistic regression
- Decision trees
- Support vector machines
- Naive Bayes

### Era 3 — Deep learning

Neural networks learn many layers of representations. Instead of manually deciding every feature, the network can learn useful internal features from rawer inputs.

### Era 4 — Foundation and generative models

Large models are trained on broad data and adapted through prompting, fine-tuning, retrieval, tools, or agents.

---

