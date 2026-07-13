---
kind: "kata"
id: "10-9"
number: "10.9"
title: "Inspect influential terms"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "10"
chapter_title: "Logistic regression: spam versus ham"
---

```python
vectorizer = spam_model.named_steps["tfidf"]
classifier = spam_model.named_steps["classifier"]

feature_names = vectorizer.get_feature_names_out()
weights = classifier.coef_[0]

most_spam = feature_names[weights.argsort()[-10:][::-1]]
most_ham = feature_names[weights.argsort()[:10]]

print("spam-associated terms:", most_spam)
print("ham-associated terms:", most_ham)
```

With tiny data, do not overinterpret the result. The exercise shows that linear text models are inspectable.

---

