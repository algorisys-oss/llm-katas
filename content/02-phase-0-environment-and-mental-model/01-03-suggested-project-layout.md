---
kind: "kata"
id: "1-3"
number: "1.3"
title: "Suggested project layout"
phase_id: "phase-0-environment-and-mental-model"
phase_title: "Phase 0 — Environment and mental model"
chapter: "1"
chapter_title: "Set up the learning environment"
---

```text
ml-ai-python/
├── .venv/
├── data/
├── notebooks/
├── models/
├── src/
│   ├── classical_ml/
│   ├── transformer/
│   └── agents/
├── tests/
├── requirements.txt
└── README.md
```

**Question:** Why separate `data`, `models`, and `src`?

Because they have different lifecycles:

- Source code is edited and reviewed.
- Data may be large, private, or externally supplied.
- Trained model files may be regenerated and may not belong in Git.

Create a `.gitignore`:

```gitignore
.venv/
__pycache__/
*.pyc
.ipynb_checkpoints/
models/*.pt
models/*.pkl
.env
```

---

