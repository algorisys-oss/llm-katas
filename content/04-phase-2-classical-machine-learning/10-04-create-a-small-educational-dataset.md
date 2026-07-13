---
kind: "kata"
id: "10-4"
number: "10.4"
title: "Create a small educational dataset"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "10"
chapter_title: "Logistic regression: spam versus ham"
---

```python
messages = [
    "Can we meet at 4 pm today?",
    "Please review the attached project update",
    "Your package will arrive tomorrow",
    "Are you free for lunch?",
    "The meeting has moved to Monday",
    "Congratulations! You won a cash prize",
    "Urgent: claim your free reward now",
    "You have been selected for a lottery",
    "Click this link to verify and win money",
    "Exclusive offer! Act now to receive bonus",
    "Please send the revised invoice",
    "Reminder: your doctor appointment is at 10",
    "Winner! Call now for your guaranteed gift",
    "Free entry in our weekly prize draw",
    "Could you share the minutes of the meeting?",
    "Your account statement is ready",
    "Limited time offer, claim cash immediately",
    "Let's discuss the deployment plan tomorrow",
    "Earn money fast from home, click now",
    "The client approved the design",
]

labels = [
    "ham", "ham", "ham", "ham", "ham",
    "spam", "spam", "spam", "spam", "spam",
    "ham", "ham", "spam", "spam", "ham",
    "ham", "spam", "ham", "spam", "ham",
]
```

> ⚠️ **Toy dataset.** This set is intentionally tiny and **not suitable for a
> production spam filter**. It exists to make the pipeline mechanics visible. Do
> not read the accuracy or the "influential terms" (10.9) as real findings — with
> this few examples they are mostly noise.

---

