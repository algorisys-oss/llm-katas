---
kind: "kata"
id: "31-2"
number: "31.2"
title: "Agent discovery"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "31"
chapter_title: "A2A: agent-to-agent communication"
---

An A2A agent publishes an **Agent Card**, commonly at a well-known endpoint. It describes:

- Identity and version
- Supported interfaces
- Input/output media types
- Capabilities such as streaming
- Skills
- Security requirements

Conceptual example:

```json
{
  "name": "Invoice Analysis Agent",
  "description": "Checks invoice and purchase-order mismatches",
  "version": "1.0.0",
  "skills": [
    {
      "id": "compare_invoice_po",
      "name": "Compare invoice with purchase order",
      "input_modes": ["application/json"],
      "output_modes": ["application/json"]
    }
  ]
}
```

Use the current A2A specification for exact fields.

---

