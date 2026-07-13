---
kind: "kata"
id: "1-4"
number: "1.4"
title: "VS Code and Jupyter"
phase_id: "phase-0-environment-and-mental-model"
phase_title: "Phase 0 — Environment and mental model"
chapter: "1"
chapter_title: "Set up the learning environment"
---

Install these VS Code extensions:

- Python
- Jupyter

Then:

1. Open the project folder.
2. Press `Ctrl+Shift+P`.
3. Choose **Python: Select Interpreter**.
4. Select the interpreter inside `.venv`.
5. Create `notebooks/00_check.ipynb`.
6. Select the same `.venv` as the notebook kernel.

### Why use both `.py` files and notebooks?

**Question:** Which is better: notebooks or Python files?

That is the wrong first question. Ask what job each tool does well.

| Need | Better default |
|---|---|
| Explore data interactively | Notebook |
| Show an experiment with commentary | Notebook |
| Build reusable functions/classes | `.py` module |
| Test and deploy code | `.py` module |
| Run a repeatable pipeline | Script/package |

A strong workflow begins in a notebook and graduates stable logic into modules.

---

