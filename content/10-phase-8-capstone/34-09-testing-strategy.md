---
kind: "kata"
id: "34-9"
number: "34.9"
title: "Testing strategy"
phase_id: "phase-8-capstone"
phase_title: "Phase 8 — Capstone"
chapter: "34"
chapter_title: "Build an AI-assisted support-triage system"
---

```python

def test_unauthorized_transaction_forces_human_review() -> None:
    result = TriageResult(
        category="billing",
        priority="medium",
        summary="Customer reports a transaction issue.",
        suggested_action="Review transaction details.",
        requires_human=False,
        spam_probability=0.02,
    )

    updated = apply_safety_rules(
        result,
        "I see an unauthorized transaction in my account",
    )

    assert updated.priority == "urgent"
    assert updated.requires_human is True
```

Test deterministic safety rules independently from model calls.

---

