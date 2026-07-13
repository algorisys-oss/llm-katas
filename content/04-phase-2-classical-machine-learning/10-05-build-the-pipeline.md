---
kind: "kata"
id: "10-5"
number: "10.5"
title: "Build the pipeline"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "10"
chapter_title: "Logistic regression: spam versus ham"
---

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

X_train, X_test, y_train, y_test = train_test_split(
    messages,
    labels,
    test_size=0.3,
    random_state=42,
    stratify=labels,
)

spam_model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            min_df=1,
        ),
    ),
    (
        "classifier",
        LogisticRegression(max_iter=1000),
    ),
])

spam_model.fit(X_train, y_train)
predictions = spam_model.predict(X_test)

print(confusion_matrix(y_test, predictions, labels=["ham", "spam"]))
print(classification_report(y_test, predictions, zero_division=0))
```

---

