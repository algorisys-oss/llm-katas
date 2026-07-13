---
kind: "kata"
id: "29-1"
number: "29.1"
title: "From one response to a loop"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "29"
chapter_title: "What makes a system an agent?"
---

A simple chat call:

```text
user input → model → answer
```

An agentic loop:

```yappy
---
title: The agent loop (repeats until done or stopped)
layout: tree-down
vSpacing: 50
---
goal [rect] "goal" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 270, height: 54, textAlign: "center", verticalAlign: "middle" }
plan [rect] "model chooses next action" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 270, height: 54, textAlign: "center", verticalAlign: "middle" }
tool [rect] "tool call / environment action" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 270, height: 54, textAlign: "center", verticalAlign: "middle" }
obs [rect] "observation" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 270, height: 54, textAlign: "center", verticalAlign: "middle" }
update [rect] "model updates plan" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 270, height: 54, textAlign: "center", verticalAlign: "middle" }
goal -> plan
plan -> tool
tool -> obs
obs -> update
update -> plan "repeat"
```

The model is not the entire agent. The agent includes:

- Instructions
- State/memory
- Tool definitions
- Execution runtime
- Permission policy
- Stop conditions
- Logging and evaluation

---

