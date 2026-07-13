---
kind: "kata"
id: "30-1"
number: "30.1"
title: "What MCP solves"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "30"
chapter_title: "MCP: connecting AI applications to tools and context"
---

Without a standard protocol, every AI host needs a custom integration for every data source and tool.

MCP standardizes how an AI application can discover and use capabilities exposed by servers.

Core capability categories include:

- **Resources:** readable context/data
- **Tools:** callable operations
- **Prompts:** reusable prompt templates

A simplified architecture:

```yappy
---
title: MCP host, clients, and servers
layout: tree-down
vSpacing: 55
hSpacing: 40
---
host [rect] "AI host / application" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 260, height: 52, textAlign: "center", verticalAlign: "middle" }
client [rect] "MCP client(s)" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 200, height: 52, textAlign: "center", verticalAlign: "middle" }
fs [rect] "filesystem MCP server" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 220, height: 52, textAlign: "center", verticalAlign: "middle" }
db [rect] "database MCP server" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 220, height: 52, textAlign: "center", verticalAlign: "middle" }
api [rect] "internal API MCP server" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 220, height: 52, textAlign: "center", verticalAlign: "middle" }
host -> client
client -> fs
client -> db
client -> api
```

---

