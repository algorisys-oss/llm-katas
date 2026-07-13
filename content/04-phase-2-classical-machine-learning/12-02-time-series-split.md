---
kind: "kata"
id: "12-2"
number: "12.2"
title: "Time-series split"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "12"
chapter_title: "Validation, regularization, and leakage"
---

Random splitting may leak the future into the past.

For forecasting, train on earlier time and validate on later time.

```text
Train: Jan–Jun → Validate: Jul
Train: Jan–Jul → Validate: Aug
Train: Jan–Aug → Validate: Sep
```

---

