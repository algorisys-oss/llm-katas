# Errata & Patch List — *Build a Tiny LLM from Scratch (Socratic Tutorial)*

Review target: `ai-ml-using-socratic-teaching.md` (source) / `.pdf`
Reviewer pass: full read, math + code spot-checked.
Severity: **P1** = fix (could mislead) · **P2** = should add · **P3** = polish.

Overall assessment: technically sound, modern, security-aware. Items below are minor; none are load-bearing correctness bugs.

**Status: C1–C4 and M1–M4 applied to the Markdown source on 2026-07-13.** Section
numbers below reflect the pre-edit PDF; chapters 17 and 22 gained one subsection
each (17.6 Visualize attention, 22.9 Plot the loss curve), shifting later
subsections by one.

---

## A. Corrections

| ID | §  | Sev | Status | Issue | Patch |
|----|----|-----|--------|-------|-------|
| C1 | 9.6 | P3 | ✅ done | RMSE computed as `mean_squared_error(...) ** 0.5`. Correct, but dated. | Added a "modern sklearn" aside showing `root_mean_squared_error` and noting `squared=False` is deprecated. |
| C2 | 21 | P3 | ✅ done | `self.lm_head.weight = self.token_embedding.weight` was tied **before** `self.apply(_initialize_weights)`, re-initializing the shared tensor twice. Harmless, but confusing. | Moved tying to **after** `self.apply(...)` and added an explanatory comment. |
| C3 | 23.3 | P2 | ✅ done | Top-1 MoE multiplies the expert output by the selected expert's **raw** softmax probability. Legitimate for top-1, but a reader may wrongly generalize it. | Added a sentence: top-2+ routing normally **renormalizes** the chosen experts' gate weights. |
| C4 | 5.7, 5.9 | P2 | ✅ done | Standardization uses `np.std` = population std (**ddof=0**); pandas `.std()` defaults to **ddof=1**, so mixing libraries gives different numbers. | Added a degrees-of-freedom caveat (NumPy `ddof=0`, pandas `ddof=1`, `StandardScaler` `ddof=0`). |

**Verified correct (no action) —** sinusoidal PE `pos / 10000^(2i/d)` (§16.3); autodiff examples `2x`, `2x+2` (§4.7, §13.8); cosine similarity 1/0/−1 (§15.5); cross-entropy/perplexity values (§22.5–22.6); `fetch_california_housing` (not the removed Boston set, §9.6); Ollama :11434 / LM Studio :1234 ports (§25–26); scaled-dot-product `/√d_k` scaling (§17.3).

---

## B. Missing points (additions)

| ID | §  | Sev | Status | Gap | Patch |
|----|----|-----|--------|-----|-------|
| M1 | 22 (train loop) | P2 | ✅ done | No **train/val loss curve**; overfitting described but never *shown*. | Added §22.9 "Plot the loss curve": collect `estimate_loss` history, plot train vs. validation, read the shape. |
| M2 | 17 (attention) | P2 | ✅ done | Attention derived but never **visualized**. | Added §17.6 "Visualize the attention weights": self-contained causal-attention `imshow` heatmap. |
| M3 | 9.6 / 10.7 | P2 | ✅ done | Classical section preaches "don't stop at one metric" but ships almost no diagnostic plots. | Added `ConfusionMatrixDisplay` in §10.7 and a **residual plot** in §9.6. |
| M4 | 10.4, 22.1 | P3 | ✅ done | Toy datasets caveated once inline; conclusions could be drawn from noise. | Converted both caveats to prominent ⚠️ callout blockquotes. |
| M5 | 9.6 / metrics | P3 | ✅ folded into C1 | (Ties to C1.) Metric-API modernization. | Single "modern sklearn metrics" note added at C1. |

---

## C. Delivery note (if these become browser katas)

Not an erratum — packaging guidance, given the goal of shipping katas as a static site (Pyodide):

- **Browser-friendly** (Pyodide-safe): §4–5 NumPy, §9 linear regression from formulas, §15–17 embeddings/attention **by hand** in NumPy, §19 sampling (temperature/top-k/top-p), §7/§11 concept chapters.
- **Needs a backend** (avoid static): §21–22 TinyLLM **training** (PyTorch-on-Pyodide is experimental per python-ai-katas README), §25–26 Ollama/LM Studio local servers, §30 MCP server, §29/§31 agent loops, §14 GPU/TPU benchmarks.
- Suggested split: ship NumPy/attention/sampling as in-browser katas; keep training + local-model + agent chapters as "run locally" with a provided `src/` scaffold matching the tutorial's own layout (§1.3).

---

## D. Fixes surfaced by executing every code cell (kata platform)

Building the interactive kata platform meant *running* all 107 code blocks through
Pyodide. That flushed out real issues the static review missed:

| ID | §  | Sev | Status | Issue | Patch |
|----|----|-----|--------|-------|-------|
| C5 | 17.5 | **P1** | ✅ done | **Genuine bug.** Causal-masking example set `T = 4` and built a 4×4 mask, then applied it to `scores` from the 3-token §17.4 example (3×3) → `IndexError`. | Derive `T = scores.shape[0]` so the mask always matches; reworded "four positions" → three, added a note that longer sequences give larger masks. |
| C6 | 17.7 | P2 | ✅ done | Naive-softmax snippet `np.exp(x) / np.exp(x).sum()` referenced an undefined `x` — an inert fragment. | Replaced with a self-contained runnable demo on large logits showing `naive → nan` vs the stable form. |
| C7 | 9.6 | P2 | ✅ done | `fetch_california_housing` needs a network download that fails in a browser sandbox, breaking the whole §9.6 flow (and the new residual plot). | Wrapped the loader in `try/except` → real data when a download is available, `make_regression` fallback otherwise. Runs everywhere now. |

**Coverage after fixes:** 74 in-browser code cells, **66 run standalone-clean**. The
remaining 8 are intentional non-runnable fragments — §8.1 estimator-interface
pseudocode (`model.fit(...)`), §12.1/12.5/12.6 cross-validation API sketches that
reference an earlier chapter's `pipeline`, and §22.7/22.9 excerpts that quote lines
from the training/generation functions. These are illustrative by design; the
surrounding prose makes that clear, and they are left as-is.

---

## E. Structure fix — incremental TinyLLM build

| ID | §  | Sev | Status | Issue | Patch |
|----|----|-----|--------|-------|-------|
| S1 | 21 | P2 | ✅ done | Chapter 21 "Complete TinyLLM implementation" dumped the **entire 538-line model as one code block** — against the book's step-by-step philosophy. | Rebuilt as **14 incremental steps** (21.1–21.14): one component per section (Config → tokenizer → dataset → attention → FFN → block → model → forward → generate → training utils → CLI → complete-file recap), each with a short "why" and its source concept. Verified every code slice is verbatim from the original and the 13 steps reassemble into the same valid module (`py_compile` OK). |

---

*Generated during review on 2026-07-13; §D/§E added after building the kata platform. Section numbers refer to the tutorial's own numbering.*
