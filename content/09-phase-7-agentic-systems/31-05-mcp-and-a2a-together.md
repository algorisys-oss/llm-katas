---
kind: "kata"
id: "31-5"
number: "31.5"
title: "MCP and A2A together"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "31"
chapter_title: "A2A: agent-to-agent communication"
---

A useful mental model:

```text
A2A: agent talks to agent
MCP: agent/host talks to tools and data
```

Example:

```text
Support coordinator
  │ A2A
  ├──────────────→ Billing agent
  │                  │ MCP
  │                  ├── invoice database
  │                  └── payment API
  │
  └──────────────→ Technical agent
                     │ MCP
                     ├── log search
                     └── deployment status
```

They are complementary, not competing layers.

---

