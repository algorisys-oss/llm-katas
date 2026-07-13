---
kind: "kata"
id: "10-6"
number: "10.6"
title: "Make predictions with probabilities"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "10"
chapter_title: "Logistic regression: spam versus ham"
---

```python
samples = [
    "Please join the architecture meeting at noon",
    "Winner! Claim your free cash reward now",
]

probabilities = spam_model.predict_proba(samples)
classes = spam_model.classes_

for text, row in zip(samples, probabilities):
    scores = dict(zip(classes, row))
    print(text)
    print(scores)
```

---

