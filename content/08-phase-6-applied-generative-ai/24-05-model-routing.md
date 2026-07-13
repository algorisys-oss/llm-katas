---
kind: "kata"
id: "24-5"
number: "24.5"
title: "Model routing"
phase_id: "phase-6-applied-generative-ai"
phase_title: "Phase 6 — Applied generative AI"
chapter: "24"
chapter_title: "Frontier hosted models versus local models"
---

A practical router can begin with deterministic rules:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Request:
    contains_sensitive_data: bool
    requires_offline: bool
    complexity: str
    input_tokens: int


def choose_backend(request: Request) -> str:
    if request.requires_offline or request.contains_sensitive_data:
        return "approved-local-model"
    if request.complexity == "high":
        return "hosted-frontier-model"
    return "cost-efficient-hosted-or-local-model"
```

Later, a learned router can be evaluated, but begin with explicit policy.

---

