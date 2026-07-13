---
kind: "kata"
id: "30-5"
number: "30.5"
title: "Security review of the note tool"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "30"
chapter_title: "MCP: connecting AI applications to tools and context"
---

The tool intentionally:

- Requires `.md` extension
- Resolves an absolute path
- Rejects directory traversal
- Writes only inside one controlled directory

Still ask:

- Should overwriting require confirmation?
- What is the maximum content size?
- Should filenames be allow-listed?
- Should writes be logged?
- Can private data enter notes?
- Who launches the server?

---

