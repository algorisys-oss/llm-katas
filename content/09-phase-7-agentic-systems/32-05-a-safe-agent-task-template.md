---
kind: "kata"
id: "32-5"
number: "32.5"
title: "A safe agent task template"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "32"
chapter_title: "CLI coding agents and GitHub CLI"
---

```text
Goal:
Implement CSV export for the report endpoint.

Scope:
- Modify only src/report/export.py and tests/test_export.py.
- Do not change database schema or dependencies.

Requirements:
- UTF-8 output
- Stable column order
- Escape commas, quotes, and newlines correctly
- Stream results instead of loading all rows

Verification:
- Run pytest tests/test_export.py
- Run ruff check on modified files
- Show the final diff and test output

Safety:
- Do not access .env or credentials
- Do not push or create a release
- Ask before executing any command outside the repository
```

This is PEOIC adapted for a coding agent.

---

