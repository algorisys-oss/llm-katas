---
kind: "kata"
id: "23-2"
number: "23.2"
title: "Mixture of Experts"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "23"
chapter_title: "Dense versus Mixture-of-Experts models"
---

An MoE layer contains several expert FFNs plus a router.

```yappy
---
title: Mixture of Experts (only top-k experts run)
layout: tree-down
vSpacing: 48
hSpacing: 34
---
token [rect] "Token" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 170, height: 50, textAlign: "center", verticalAlign: "middle" }
router [rect] "Router scores experts" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 250, height: 50, textAlign: "center", verticalAlign: "middle" }
e1 [rect] "Expert 1 (selected)" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 190, height: 50, textAlign: "center", verticalAlign: "middle" }
e2 [rect] "Expert 2 (selected)" { backgroundColor: "#eae2f5", strokeColor: "#6a3aa0", width: 190, height: 50, textAlign: "center", verticalAlign: "middle" }
e3 [rect] "Expert 3 (idle)" { backgroundColor: "#eef1f4", strokeColor: "#9aa4b0", width: 190, height: 50, textAlign: "center", verticalAlign: "middle" }
combine [rect] "Combine selected outputs" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 250, height: 50, textAlign: "center", verticalAlign: "middle" }
token -> router
router -> e1
router -> e2
router -> e3
e1 -> combine
e2 -> combine
```

The router scores every expert, but only the selected (top-k) experts run and feed
the combined output — that is how an MoE holds many parameters yet activates few
per token.

An MoE can have many total parameters while activating only a subset per token.

---

