---
kind: "kata"
id: "32-6"
number: "32.6"
title: "Use Git worktrees for parallel agents"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "32"
chapter_title: "CLI coding agents and GitHub CLI"
---

Two agents editing the same working tree can overwrite or conflict with each other.

```bash
git worktree add ../ml-ai-feature-a -b feature/a
git worktree add ../ml-ai-feature-b -b feature/b
```

Each agent gets an isolated branch and directory. Integration still requires review and testing.

---

