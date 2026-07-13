---
kind: "kata"
id: "25-1"
number: "25.1"
title: "Install and verify"
phase_id: "phase-6-applied-generative-ai"
phase_title: "Phase 6 — Applied generative AI"
chapter: "25"
chapter_title: "Run a local model with Ollama"
---

Follow the current official Ollama installation instructions for your operating system. Then verify:

```bash
ollama --version
```

List installed models:

```bash
ollama list
```

Run a model selected from the current Ollama library:

```bash
ollama run <model-name>
```

Model names and hardware requirements change, so choose a model that fits your RAM/VRAM rather than copying an arbitrary large model name.

---

