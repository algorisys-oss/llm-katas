---
kind: "kata"
id: "10-11"
number: "10.11"
title: "Save and load the pipeline"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "10"
chapter_title: "Logistic regression: spam versus ham"
---

For a trusted local artifact:

```python
import joblib

joblib.dump(spam_model, "models/spam_pipeline.joblib")
loaded_model = joblib.load("models/spam_pipeline.joblib")
```

Security warning: pickle/joblib-style formats can execute code while loading. Never load untrusted model files.

---

