---
kind: "kata"
id: "34-2"
number: "34.2"
title: "Architecture"
phase_id: "phase-8-capstone"
phase_title: "Phase 8 — Capstone"
chapter: "34"
chapter_title: "Build an AI-assisted support-triage system"
---

```yappy
---
title: Support-triage system architecture
layout: tree-down
vSpacing: 40
hSpacing: 34
---
ticket [rect] "Incoming ticket" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 260, height: 46, textAlign: "center", verticalAlign: "middle" }
valid [rect] "Validation and PII handling" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
spam [rect] "Classical spam classifier" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
quarantine [rect] "Quarantine / review policy" { backgroundColor: "#fdeede", strokeColor: "#b26a00", width: 260, height: 46, textAlign: "center", verticalAlign: "middle" }
rules [rect] "Deterministic routing rules" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
llm [rect] "LLM structured triage" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
schema [rect] "Schema validation" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
tools [rect] "Optional tools through MCP" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
acct [rect] "account lookup (read)" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 220, height: 46, textAlign: "center", verticalAlign: "middle" }
status [rect] "system status (read)" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 220, height: 46, textAlign: "center", verticalAlign: "middle" }
draft [rect] "draft response (reversible)" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 240, height: 46, textAlign: "center", verticalAlign: "middle" }
approve [rect] "Human approval for send/write" { backgroundColor: "#fdeede", strokeColor: "#b26a00", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
audit [rect] "Audit log and evaluation" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
ticket -> valid
valid -> spam
spam -> quarantine "spam"
spam -> rules "pass"
rules -> llm
llm -> schema
schema -> tools
tools -> acct
tools -> status
tools -> draft
acct -> approve
status -> approve
draft -> approve
approve -> audit
```

---

