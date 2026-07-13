---
kind: "kata"
id: "10-3"
number: "10.3"
title: "How text becomes numbers"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "10"
chapter_title: "Logistic regression: spam versus ham"
---

Models do not directly consume strings. A classical approach is TF-IDF.

### Term frequency

How often a term appears in a document.

### Inverse document frequency

Downweights terms that appear in many documents.

A simplified form:

\[
TFIDF(t,d) = TF(t,d) \times \log\frac{N}{DF(t)}
\]

Words such as “the” may occur often everywhere and therefore carry less discriminatory value than words such as “prize” or “verification”.

---

