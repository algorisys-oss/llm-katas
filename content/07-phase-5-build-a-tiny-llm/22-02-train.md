---
kind: "kata"
id: "22-2"
number: "22.2"
title: "Train"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

```bash
python src/transformer/tinyllm.py train \
  --text data/tiny_corpus.txt \
  --checkpoint models/tinyllm.pt \
  --steps 1000
```

CPU training is feasible at this tiny scale, but speed varies by machine.

---

