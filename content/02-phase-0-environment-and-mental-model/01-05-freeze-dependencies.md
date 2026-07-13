---
kind: "kata"
id: "1-5"
number: "1.5"
title: "Freeze dependencies"
phase_id: "phase-0-environment-and-mental-model"
phase_title: "Phase 0 — Environment and mental model"
chapter: "1"
chapter_title: "Set up the learning environment"
---

After installation:

```bash
python -m pip freeze > requirements-lock.txt
```

To recreate:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
```

### Checkpoint

Answer without looking back:

1. What problem does a virtual environment solve?
2. Why can the notebook kernel differ from the terminal interpreter?
3. Which files should normally be excluded from Git?

<details>
<summary>Suggested answers</summary>

1. It isolates project dependencies.
2. Jupyter chooses a kernel independently; it may point to another Python environment.
3. Virtual environments, caches, secrets, large generated models, and often private/raw data.

</details>

---

