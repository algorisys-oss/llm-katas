---
kind: "kata"
id: "28-2"
number: "28.2"
title: "Deterministic checks"
phase_id: "phase-6-applied-generative-ai"
phase_title: "Phase 6 — Applied generative AI"
chapter: "28"
chapter_title: "Evaluate prompts systematically"
---

Example output schema:

```json
{
  "category": "billing",
  "priority": "high",
  "summary": "Customer reports duplicate charge",
  "requires_human": true
}
```

Validate:

```python
from __future__ import annotations

from typing import Any


ALLOWED_CATEGORIES = {"billing", "technical", "account", "other"}
ALLOWED_PRIORITIES = {"low", "medium", "high", "urgent"}


def validate_triage(result: dict[str, Any]) -> list[str]:
    errors: list[str] = []

    if result.get("category") not in ALLOWED_CATEGORIES:
        errors.append("invalid category")
    if result.get("priority") not in ALLOWED_PRIORITIES:
        errors.append("invalid priority")
    if not isinstance(result.get("summary"), str):
        errors.append("summary must be a string")
    if not isinstance(result.get("requires_human"), bool):
        errors.append("requires_human must be boolean")

    return errors
```

---

