---
kind: "kata"
id: "27-6"
number: "27.6"
title: "Complete PEOIC example"
phase_id: "phase-6-applied-generative-ai"
phase_title: "Phase 6 — Applied generative AI"
chapter: "27"
chapter_title: "Prompting with the PEOIC template"
---

```text
P — Purpose and persona
You are a senior ML engineer mentoring a backend developer. Teach the concept of data leakage patiently and precisely.

E — Expected result
After reading, the learner must be able to recognize target leakage, train/test contamination, time leakage, and group leakage.

O — Output format
Produce:
1. Definition
2. Four worked examples
3. One incorrect pipeline and corrected pipeline in Python
4. A six-question Socratic quiz
5. Answer key

I — Inputs and context
The example system predicts whether a customer will default in the next 90 days. Data contains customer transactions, collection calls, and loan status updates.

C — Constraints and checks
Do not use future information as a feature. Explain exactly why each example leaks. Keep code compatible with scikit-learn pipelines. Before finishing, verify that all four leakage types were covered.
```

---

