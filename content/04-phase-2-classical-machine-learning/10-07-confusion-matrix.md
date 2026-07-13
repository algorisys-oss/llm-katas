---
kind: "kata"
id: "10-7"
number: "10.7"
title: "Confusion matrix"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "10"
chapter_title: "Logistic regression: spam versus ham"
---

For spam as the positive class:

| Reality / prediction | Predicted ham | Predicted spam |
|---|---:|---:|
| Actual ham | True negative | False positive |
| Actual spam | False negative | True positive |

### Precision

Of messages predicted as spam, how many were actually spam?

\[
Precision = \frac{TP}{TP + FP}
\]

### Recall

Of all actual spam messages, how many did we catch?

\[
Recall = \frac{TP}{TP + FN}
\]

### F1

Harmonic mean of precision and recall:

\[
F1 = 2\frac{Precision \cdot Recall}{Precision + Recall}
\]

### See it, don't just print it

A confusion matrix is easier to read as a plot than as raw counts. scikit-learn
draws one directly from the fitted model:

```python
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

ConfusionMatrixDisplay.from_estimator(
    spam_model,
    X_test,
    y_test,
    labels=["ham", "spam"],
    cmap="Blues",
)
plt.title("Spam classifier confusion matrix")
plt.savefig("models/confusion_matrix.png", dpi=120, bbox_inches="tight")
```

The off-diagonal cells are your errors: the top-right is false positives (ham
flagged as spam), the bottom-left is false negatives (spam that slipped through).
Chapter 10.8 asks which of those you can least afford — the plot shows their
relative size at a glance.

---

