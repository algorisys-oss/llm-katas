---
kind: "kata"
id: "31-6"
number: "31.6"
title: "Multi-agent design questions"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "31"
chapter_title: "A2A: agent-to-agent communication"
---

Before splitting one system into many agents, ask:

1. Are boundaries clear?
2. Does delegation improve quality or ownership?
3. Can a deterministic service do the job better?
4. How are retries and duplicate actions handled?
5. How is identity propagated?
6. Which agent is accountable for the final answer?
7. How are loops prevented?
8. How are budgets and time limits enforced?
9. What happens when agents disagree?
10. How are traces correlated across services?

Multiple agents add network and coordination failure modes. Use them when boundaries and benefits justify the complexity.

---

