---
kind: "kata"
id: "22-8"
number: "22.8"
title: "Why cache keys and values in production?"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

Our educational generator recomputes attention for the entire context at every new token.

A production decoder commonly caches previous keys and values:

```yappy
---
title: KV cache: reuse prior keys and values
layout: tree-down
vSpacing: 46
hSpacing: 40
---
gen [rect] "Generate the next token" { backgroundColor: "#f3eef5", strokeColor: "#8e1f5c", width: 260, height: 50, textAlign: "center", verticalAlign: "middle" }
without [rect] "Without cache: recompute K/V for the whole context (slow)" { backgroundColor: "#fdeede", strokeColor: "#b26a00", width: 320, height: 84, textAlign: "center", verticalAlign: "middle" }
withc [rect] "With KV cache: project only the new token, reuse prior K/V (fast)" { backgroundColor: "#dcfce7", strokeColor: "#16a34a", width: 320, height: 84, textAlign: "center", verticalAlign: "middle" }
cost [rect] "Cache memory grows with length x layers x heads x batch" { backgroundColor: "#eef1f4", strokeColor: "#9aa4b0", width: 300, height: 52, textAlign: "center", verticalAlign: "middle" }
gen -> without
gen -> withc
withc -> cost
```

The KV cache improves generation speed but uses memory that grows with sequence length, layers, heads, and batch size.

---

