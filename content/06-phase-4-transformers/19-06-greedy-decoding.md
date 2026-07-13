---
kind: "kata"
id: "19-6"
number: "19.6"
title: "Greedy decoding"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "19"
chapter_title: "Temperature, Top-K, and Top-P"
---

Greedy decoding chooses `argmax` every time:

```python
next_token = int(np.argmax(logits))
```

It is deterministic but can become repetitive or miss better sequence-level possibilities.

---

