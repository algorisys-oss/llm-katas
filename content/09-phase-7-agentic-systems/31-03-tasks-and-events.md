---
kind: "kata"
id: "31-3"
number: "31.3"
title: "Tasks and events"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "31"
chapter_title: "A2A: agent-to-agent communication"
---

An agent interaction may be long-running. A task can move through states such as:

```text
submitted → working → completed
                    ↘ failed
                    ↘ canceled
```

Streaming events can report:

- Status changes
- Partial messages
- Artifacts
- Completion
- Failure

---

