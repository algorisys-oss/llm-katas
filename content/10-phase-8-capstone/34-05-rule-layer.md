---
kind: "kata"
id: "34-5"
number: "34.5"
title: "Rule layer"
phase_id: "phase-8-capstone"
phase_title: "Phase 8 — Capstone"
chapter: "34"
chapter_title: "Build an AI-assisted support-triage system"
---

```python
from dataclasses import replace


def apply_safety_rules(
    result: TriageResult,
    message: str,
) -> TriageResult:
    lower = message.lower()

    urgent_signals = (
        "account hacked",
        "unauthorized transaction",
        "data breach",
        "service completely down",
    )

    if any(signal in lower for signal in urgent_signals):
        return replace(
            result,
            priority="urgent",
            requires_human=True,
        )

    if result.spam_probability >= 0.90:
        return replace(result, requires_human=True)

    return result
```

The rule layer is visible and testable. It should not silently overwrite model outputs without logging.

---

