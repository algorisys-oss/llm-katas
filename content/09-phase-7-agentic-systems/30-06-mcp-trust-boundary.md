---
kind: "kata"
id: "30-6"
number: "30.6"
title: "MCP trust boundary"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "30"
chapter_title: "MCP: connecting AI applications to tools and context"
---

An MCP server can potentially access local files, databases, credentials, or networks. Treat installation like installing executable software.

Before enabling a server:

1. Verify its source and publisher.
2. Inspect requested permissions.
3. Pin or review updates.
4. Use least-privilege credentials.
5. Run in a sandbox/container when practical.
6. Do not expose secrets through tool output.
7. Add approval for risky side effects.

---

