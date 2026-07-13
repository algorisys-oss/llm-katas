---
kind: "kata"
id: "22-3"
number: "22.3"
title: "Generate"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

```bash
python src/transformer/tinyllm.py generate \
  --checkpoint models/tinyllm.pt \
  --prompt "machine " \
  --tokens 200 \
  --temperature 0.8 \
  --top-k 20 \
  --top-p 0.95
```

---

