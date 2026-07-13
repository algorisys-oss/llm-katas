---
kind: "kata"
id: "22-1"
number: "22.1"
title: "Prepare text"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

Create `data/tiny_corpus.txt`. Use text you are permitted to process. A useful learning corpus should be longer than a few paragraphs and internally consistent.

For a quick test:

```bash
mkdir -p data models src/transformer
```

You can create a small synthetic corpus:

```python
from pathlib import Path

sentences = [
    "machine learning finds patterns in data.\n",
    "a model learns parameters by reducing loss.\n",
    "validation measures generalization on unseen examples.\n",
    "attention combines values using query and key scores.\n",
    "a transformer uses attention and feed forward layers.\n",
]

text = "".join(sentences * 500)
Path("data/tiny_corpus.txt").write_text(text, encoding="utf-8")
```

> ⚠️ **Smoke-test corpus only.** Repeating five sentences 500 times lets the model
> memorize a pattern fast, but it will produce repetitive output and its loss says
> nothing about real language modeling. Use a longer, genuinely varied corpus
> before drawing any conclusion about model quality.

---

