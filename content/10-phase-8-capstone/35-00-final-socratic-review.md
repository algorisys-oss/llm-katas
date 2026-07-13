---
kind: "chapter"
id: "ch-35"
number: "35"
title: "Final Socratic review"
phase_id: "phase-8-capstone"
phase_title: "Phase 8 — Capstone"
---

Try to answer aloud.

## Foundations

1. What is the difference between a parameter and hyperparameter?
2. Why can low training loss coexist with poor deployment performance?
3. Why must a test set remain untouched during model selection?

## Data

4. Why is a NumPy array not just a faster Python list?
5. What does `axis=0` mean in a feature matrix?
6. How can imputation cause leakage?

## Classical ML

7. Why is logistic regression a classifier despite its name?
8. When is precision more important than recall?
9. Why use a pipeline?
10. Why can accuracy be misleading?

## Transformers

11. Why are token IDs not directly meaningful quantities?
12. Why does attention need positional information?
13. What do Q, K, and V do?
14. Why divide attention scores by `√d_k`?
15. Why is a causal mask necessary?
16. What is the difference between parameters and activations?
17. What job does the FFN perform compared with attention?

## Generation

18. What does temperature change?
19. How do Top-K and Top-P differ?
20. Why can low temperature increase repetition?

## Architecture

21. What is the difference between dense and MoE active parameters?
22. What does MCP standardize?
23. What does A2A standardize?
24. Why are multi-agent systems not automatically better than one agent?
25. Which actions should require human approval?

<details>
<summary>Compact answer guide</summary>

1. Parameters are learned; hyperparameters configure learning/model design.
2. Overfitting, leakage, drift, mismatch, or bad metrics.
3. Repeated use adapts decisions to it.
4. It is homogeneous, shaped, vectorized numerical storage with different semantics.
5. Collapse/aggregate across rows, leaving per-column results.
6. Statistics calculated on validation/test data influence training.
7. It models class probability using a logistic link over a linear score.
8. When false positives are particularly costly.
9. To keep fitted preprocessing and model behavior consistent and leakage-safe.
10. Majority classes can dominate it.
11. IDs are arbitrary category indices.
12. Token order changes meaning.
13. Query asks, key advertises, value carries content.
14. To control dot-product magnitude and softmax saturation.
15. Next-token prediction must not see future tokens.
16. Parameters persist; activations are input-dependent intermediate values.
17. Attention mixes positions; FFN transforms each position's channels.
18. Distribution sharpness during sampling.
19. Top-K keeps a fixed count; Top-P keeps an adaptive probability mass.
20. It repeatedly favors the most likely continuation.
21. MoE stores many experts but activates selected ones per token.
22. AI application/host connections to tools, resources, and prompts.
23. Discovery and communication between agents.
24. They add coordination, network, security, and reliability complexity.
25. Risky, external, financial, destructive, privileged, or irreversible actions.

</details>

---

