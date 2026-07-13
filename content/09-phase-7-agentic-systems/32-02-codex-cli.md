---
kind: "kata"
id: "32-2"
number: "32.2"
title: "Codex CLI"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "32"
chapter_title: "CLI coding agents and GitHub CLI"
---

Codex CLI is OpenAI's local terminal coding agent. Current official installation supports a direct installer and package-manager options. After installation, start it in a repository and review its permission/approval configuration before allowing command execution.

Responsible workflow:

```text
1. Ask it to inspect, not edit.
2. Ask for a plan.
3. Approve a bounded task.
4. Review the diff.
5. Run tests and static checks.
6. Commit only after human review.
```

---

