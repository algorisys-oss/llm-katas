---
kind: "kata"
id: "29-3"
number: "29.3"
title: "Tool contracts"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "29"
chapter_title: "What makes a system an agent?"
---

A tool description should state:

- Name
- Purpose
- Input schema
- Output schema
- Side effects
- Required permissions
- Failure modes

Example:

```json
{
  "name": "create_support_ticket",
  "description": "Create a support ticket after explicit user confirmation",
  "input_schema": {
    "type": "object",
    "properties": {
      "summary": {"type": "string"},
      "priority": {"enum": ["low", "medium", "high"]}
    },
    "required": ["summary", "priority"]
  },
  "side_effect": "writes to ticketing system",
  "requires_confirmation": true
}
```

---

