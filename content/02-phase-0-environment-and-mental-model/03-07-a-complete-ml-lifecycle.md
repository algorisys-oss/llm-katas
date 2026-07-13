---
kind: "kata"
id: "3-7"
number: "3.7"
title: "A complete ML lifecycle"
phase_id: "phase-0-environment-and-mental-model"
phase_title: "Phase 0 — Environment and mental model"
chapter: "3"
chapter_title: "Core concepts of machine learning"
---

```yappy
---
title: The ML lifecycle (the model is one box)
layout: tree-down
vSpacing: 34
---
problem [rect] "Problem definition" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
collect [rect] "Data collection" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
clean [rect] "Data validation and cleaning" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
split [rect] "Train / validation / test split" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
baseline [rect] "Baseline" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
features [rect] "Feature engineering / preprocessing" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
train [rect] "Training" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
eval [rect] "Evaluation and error analysis" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
deploy [rect] "Deployment" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
monitor [rect] "Monitoring and retraining" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 300, height: 46, textAlign: "center", verticalAlign: "middle" }
problem -> collect
collect -> clean
clean -> split
split -> baseline
baseline -> features
features -> train
train -> eval
eval -> deploy
deploy -> monitor
```

The model is one box in a larger system.

---

