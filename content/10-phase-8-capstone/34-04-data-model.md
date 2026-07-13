---
kind: "kata"
id: "34-4"
number: "34.4"
title: "Data model"
phase_id: "phase-8-capstone"
phase_title: "Phase 8 — Capstone"
chapter: "34"
chapter_title: "Build an AI-assisted support-triage system"
---

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


Category = Literal["billing", "technical", "account", "other"]
Priority = Literal["low", "medium", "high", "urgent"]


@dataclass(frozen=True)
class TriageResult:
    category: Category
    priority: Priority
    summary: str
    suggested_action: str
    requires_human: bool
    spam_probability: float
```

---

