# Build a Tiny LLM from Scratch

A hands-on course that takes a Python beginner from NumPy to a from-scratch Tiny
LLM and agentic systems — taught Socratically (question → predict → run →
explain). It ships in three forms: a **book**, an **interactive kata platform**,
and the **Markdown source** they're both generated from.

## What's in here

| Path | What it is |
|---|---|
| [`content/`](content/) | **The tutorial — canonical source.** One Markdown file per kata (`content/<phase>/<CC>-<SS>-<slug>.md` with YAML frontmatter), 12 phases · 39 chapters · 231 katas. Edit here. |
| `docs/ai-ml-using-socratic-teaching.pdf` | The book, generated from `content/` (A4, 153 pp., typeset math + syntax-highlighted code). |
| [`src/transformer/tinyllm.py`](src/transformer/tinyllm.py) | The **complete TinyLLM reference** — chapter 21 assembled into one runnable file (train / generate CLI) so you can diff your build against a known-good version. |
| [`app/`](app/) | The **interactive kata platform** — a 100% static site that runs the Python cells in your browser. |
| [`scripts/`](scripts/) | Content pipeline (see below). |
| [`ERRATA.md`](ERRATA.md) | Errata & patch list — every correction and addition made to the tutorial, with status. |
| [`README-katas.md`](README-katas.md) | Detailed docs for the kata platform (deploy, regenerate, execution model). |

**Layout matches your other katas** (`opencv-python-katas`, `python-ai-katas`):
per-kata Markdown files are the source of truth; everything else
(`app/katas.json`, the assembled `build/tutorial.md`, the PDF) is generated.

```
content/
  00-introduction/00-overview.md
  03-phase-1-numerical-and-tabular-data/
    04-00-python-list-vs-numpy-array-vs-tensor.md   # chapter intro
    04-03-key-distinctions.md                        # a kata (frontmatter + body)
    ...
```

## The curriculum

Phase 0 Environment · 1 NumPy & tabular data · 2 Classical ML · 3 Tensors &
hardware · 4 Transformers · 5 Build a Tiny LLM · 6 Applied generative AI ·
7 Agentic systems (MCP/A2A) · 8 Capstone (support-triage system).

## Three ways to use it

### 1. Read the book
Open [`docs/ai-ml-using-socratic-teaching.pdf`](docs/ai-ml-using-socratic-teaching.pdf).

### 2. Run the interactive katas (recommended)
A buildless static app — read the concept, edit the code, hit **Run**, see output.
Python executes in the browser via [Pyodide](https://pyodide.org); no server.

```bash
cd app
python3 -m http.server 8000     # → http://localhost:8000
```

NumPy / pandas / scikit-learn / matplotlib cells run in-browser (matplotlib plots
render inline). PyTorch / TensorFlow / MCP / local-model cells are badged
**⚑ run locally** with a Copy button. See [`README-katas.md`](README-katas.md) for
deploying to GitHub Pages.

### 3. Edit the source, regenerate everything
Edit the per-kata files under `content/`, then rebuild all artifacts:

```bash
bash scripts/build.sh      # → app/katas.json + build/tutorial.md + the PDF
```

(`dev.sh` also auto-regenerates `app/katas.json` on start if any `content/` file
is newer.)

## Content pipeline (`scripts/`)

| Script | Does |
|---|---|
| `extract_katas.py content app/katas.json` | Per-kata files → the kata app's JSON bundle (tags each cell in-browser vs run-locally) |
| `assemble.py content build/tutorial.md` | Per-kata files → one assembled Markdown |
| `build_pdf.py` + Chrome | Assembled Markdown → the PDF |
| `build.sh` | Runs all of the above |
| `split_katas.py` | One-time migration that created `content/` from the old monolith (kept for reference) |
| `katalib.py` | Shared: slugify, frontmatter I/O, `build_tree(content/)` |

## Toolchain

- **Book:** Python `markdown` → styled HTML (MathJax for formulas, Pygments for
  code) → headless Chrome `--print-to-pdf`. No LaTeX required.
- **Kata app:** vanilla HTML/JS + CodeMirror + Pyodide + MathJax, all from CDN.
  No `npm`, no build step.
- **Round-trip safe:** `assemble.py` reproduces the original monolith byte-for-byte
  from `content/`, so splitting into per-kata files changed no content.

## Quality status

- The tutorial was reviewed end-to-end; corrections and additions are logged in
  [`ERRATA.md`](ERRATA.md) (C1–C7, M1–M4 — all applied).
- Every code cell was **executed** against Pyodide while building the platform,
  which surfaced and fixed three real issues (§17.5 causal-mask shape bug, §17.7
  inert snippet, §9.6 dataset-download dependency).
- Coverage: the current bundle has **95 in-browser (Pyodide) cells** and **45
  run-locally cells**. The original end-to-end execution audit covered 74
  in-browser cells (66 standalone-clean; 8 intentional illustrative fragments —
  API sketches / code excerpts, noted in ERRATA §D); cells added since that audit
  have not been individually re-verified.

## Related projects

Sibling kata platforms by the same author: `python-katas`, `python-ai-katas`
(SolidJS + Pyodide static build), `opencv-python-katas`. This project follows the
buildless-static spirit of those, purpose-built for the Socratic tutorial content.
