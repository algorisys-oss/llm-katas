---
kind: "kata"
id: "2-3"
number: "2.3"
title: "AI, ML, deep learning, and generative AI"
phase_id: "phase-0-environment-and-mental-model"
phase_title: "Phase 0 — Environment and mental model"
chapter: "2"
chapter_title: "A compact history of AI"
---

```yappy
---
title: AI contains ML contains deep learning
layout: tree-down
vSpacing: 55
hSpacing: 40
---
ai [rect] "Artificial Intelligence" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 250, height: 52, textAlign: "center", verticalAlign: "middle" }
ml [rect] "Machine Learning" { backgroundColor: "#dbeafe", strokeColor: "#2563eb", width: 230, height: 52, textAlign: "center", verticalAlign: "middle" }
classical [rect] "Classical ML" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 200, height: 52, textAlign: "center", verticalAlign: "middle" }
dl [rect] "Deep Learning" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 200, height: 52, textAlign: "center", verticalAlign: "middle" }
gen [rect] "Generative / Foundation Models" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 260, height: 52, textAlign: "center", verticalAlign: "middle" }
ai -> ml
ml -> classical
ml -> dl
dl -> gen
```

This nesting is useful but imperfect. “AI” is a broad engineering goal; “machine learning” is one major approach.

### Mini exercise

Classify each system:

1. A hard-coded tax calculator
2. A decision tree that predicts loan default
3. A CNN that classifies X-rays
4. A Transformer that writes text

<details>
<summary>Answer</summary>

1. Software automation, but usually not ML.
2. Classical supervised ML.
3. Deep supervised learning.
4. Deep generative/foundation-model system.

</details>

---

