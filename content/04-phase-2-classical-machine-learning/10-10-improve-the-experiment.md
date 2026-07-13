---
kind: "kata"
id: "10-10"
number: "10.10"
title: "Improve the experiment"
phase_id: "phase-2-classical-machine-learning"
phase_title: "Phase 2 — Classical machine learning"
chapter: "10"
chapter_title: "Logistic regression: spam versus ham"
---

Use a real dataset and add:

- duplicate detection,
- sender/domain features,
- character n-grams,
- URL counts,
- class weighting,
- cross-validation,
- threshold tuning,
- calibration,
- drift monitoring.

### Leakage examples

- A field inserted only after moderation.
- A spam label embedded in a filename.
- Duplicate messages split across train and test.
- Future information included in training features.

---

