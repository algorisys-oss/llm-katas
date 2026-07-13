---
kind: "kata"
id: "24-2"
number: "24.2"
title: "Decision dimensions"
phase_id: "phase-6-applied-generative-ai"
phase_title: "Phase 6 — Applied generative AI"
chapter: "24"
chapter_title: "Frontier hosted models versus local models"
---

| Dimension | Hosted/frontier service | Local/open-weight deployment |
|---|---|---|
| Setup | Usually quick API access | Model/runtime/hardware setup |
| Model capability | Often strongest general capability | Depends on model and hardware |
| Data control | Governed by provider terms/configuration | Can remain on controlled infrastructure |
| Offline use | Usually no | Possible after model download |
| Cost model | Per-token/request/subscription | Hardware, electricity, operations |
| Customization | Prompting, tools, fine-tuning options | Quantization, fine-tuning, serving control |
| Scaling | Provider handles much of it | You operate capacity and reliability |
| Latency | Network plus provider queue/runtime | Local/network topology dependent |
| Model updates | Provider-managed and sometimes changing | You choose when to upgrade |

Do not equate “local” with automatically private. A local application may still send telemetry, call remote tools, load malicious extensions, or expose an unauthenticated network endpoint.

---

