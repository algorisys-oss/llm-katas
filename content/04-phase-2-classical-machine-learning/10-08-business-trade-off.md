---
kind: "kata"
id: "10-8"
number: "10.8"
title: "Business trade-off"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "10"
chapter_title: "Logistic regression: spam versus ham"
---

**Question:** Which is worse?

1. A spam message reaches the inbox.
2. A legitimate business email is hidden as spam.

The answer depends on the product and user. This is why the probability threshold should be a business decision supported by validation data.

```python
import numpy as np

spam_index = list(spam_model.classes_).index("spam")
spam_prob = spam_model.predict_proba(X_test)[:, spam_index]

threshold = 0.80
custom_predictions = np.where(spam_prob >= threshold, "spam", "ham")
```

Raising the threshold usually:

- reduces false positives,
- may increase false negatives.

---

