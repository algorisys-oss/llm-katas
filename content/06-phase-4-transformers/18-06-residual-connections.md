---
kind: "kata"
id: "18-6"
number: "18.6"
title: "Residual connections"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "18"
chapter_title: "Multi-head attention, residuals, normalization, and FFN"
---

Instead of replacing `x`, a block adds a transformation:

\[
y = x + F(x)
\]

This creates a direct information and gradient path.

---

