---
kind: "kata"
id: "24-4"
number: "24.4"
title: "Build a small evaluation set"
phase_id: "phase-6-applied-generative-ai"
phase_title: "Phase 6 — Applied generative AI"
chapter: "24"
chapter_title: "Frontier hosted models versus local models"
---

Do not choose a model using one impressive conversation.

Create 30–200 representative cases with:

- Input
- Expected properties
- Reference answer where possible
- Safety constraints
- Latency target
- Cost measurement
- Human rating rubric

Example JSONL:

```json
{"id":"ticket-001","input":"Customer cannot reset password","must_include":["identity verification","reset steps"],"must_not_include":["ask for password"]}
{"id":"ticket-002","input":"Invoice total does not match purchase order","must_include":["invoice number","PO number","line-item comparison"]}
```

Use the same set across models and prompt versions.

---

