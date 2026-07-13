---
kind: "kata"
id: "11-6"
number: "11.6"
title: "Naive Bayes"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "11"
chapter_title: "Other major classical ML algorithms"
---

Uses Bayes' rule with a simplifying feature-independence assumption. Despite the
"naive" assumption, it is fast and a strong text baseline.

```yappy
---
title: Naive Bayes picks the most probable class
layout: tree-down
vSpacing: 44
hSpacing: 40
---
prior [rect] "P(class) - how common each class is" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 300, height: 64, textAlign: "center", verticalAlign: "middle" }
like [rect] "P(feature | class) for each feature (assumed independent)" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 340, height: 72, textAlign: "center", verticalAlign: "middle" }
post [rect] "P(class | features) proportional to prior x likelihoods" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 340, height: 68, textAlign: "center", verticalAlign: "middle" }
pick [rect] "predict the class with the highest posterior" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 320, height: 64, textAlign: "center", verticalAlign: "middle" }
prior -> post
like -> post
post -> pick
```

### Build it step by step

**1. Turn text into word counts, then fit.** `MultinomialNB` is the classic
bag-of-words classifier; a `Pipeline` ties the vectorizer to the model.

```python
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

texts = [
    "free money now", "win a cash prize", "claim your free reward",
    "urgent limited offer", "meeting at noon", "project deadline tomorrow",
    "lunch plans today", "please review the report",
]
labels = ["spam", "spam", "spam", "spam", "ham", "ham", "ham", "ham"]

model = make_pipeline(CountVectorizer(), MultinomialNB())
model.fit(texts, labels)
print(model.predict(["free cash reward now", "the meeting agenda"]))
```

**2. Look at the probabilities, not just the label.** Naive Bayes returns a
posterior per class.

```python
for text, probs in zip(
    ["free cash reward now", "the meeting agenda"],
    model.predict_proba(["free cash reward now", "the meeting agenda"]),
):
    print(text, "->", dict(zip(model.classes_, probs.round(3))))
```

This dataset is intentionally tiny — it shows the mechanics, not production accuracy.
