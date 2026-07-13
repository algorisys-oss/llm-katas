---
kind: "kata"
id: "25-3"
number: "25.3"
title: "Local API security"
phase_id: "phase-6-applied-generative-ai"
phase_title: "Phase 6 — Applied generative AI"
chapter: "25"
chapter_title: "Run a local model with Ollama"
---

Before exposing a local-model server to a LAN or the internet, ask:

- Is authentication enabled?
- Is TLS used?
- Who can submit prompts?
- Can the model invoke tools?
- Are prompt/response logs sensitive?
- Are resource limits in place?
- Can one request exhaust memory?

A localhost service should not casually become a public endpoint.

---

