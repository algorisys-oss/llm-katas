# AI/ML Using Socratic Teaching — Interactive Kata Platform

A **100% static, buildless** kata platform generated from the per-kata Markdown
tree in [`content/`](content/). Read the concept, answer the Socratic question,
edit the code, and **run Python in the browser** — no server, no `npm`, no build
step.

## Stack

| Concern | Choice |
|---|---|
| UI | Plain HTML + vanilla JS (ES) — no framework |
| Editor | CodeMirror 5 (CDN) |
| Python execution | Pyodide (CDN) — runs in-browser via WebAssembly |
| Math | MathJax 3 (CDN) — renders the tutorial's LaTeX formulas |
| Content | `app/katas.json`, generated from `content/` |

Everything loads from CDNs, so the whole thing is static files.

## Layout

```
content/            # canonical source — one Markdown file per kata (edit here)
app/
  index.html        # shell + CDN script tags
  app.js            # sidebar, routing, CodeMirror cells, Pyodide run loop
  styles.css        # purple Socratic theme (light + dark)
  katas.json        # generated from content/ (do not hand-edit)
scripts/
  extract_katas.py    # content/ -> app/katas.json
  assemble.py         # content/ -> build/tutorial.md
  build_pdf.py        # assembled Markdown -> PDF (with Chrome)
  render_diagrams.mjs # ```yappy diagrams -> app/diagrams/*.svg (offline, via yappy)
  build.sh            # regenerate everything
  katalib.py          # shared helpers
app/diagrams/         # committed SVGs (so the static site needs no yappy at runtime)
```

## Diagrams (yappydraw)

Author a diagram inline in any kata with a ` ```yappy ` fence (yappy's YSL DSL):

````
```yappy
---
title: From text to logits
layout: tree-down
---
text [rect] "text"
tokens [rect] "tokens"
text -> tokens
```
````

- **Render** to SVG (offline) — start yappy once
  (`cd ~/work/algo/yappy && npx vite --port 5173 --strictPort`), then
  `node scripts/render_diagrams.mjs` (or just `bash scripts/build.sh`, which
  auto-renders when yappy is reachable). SVGs are named per chapter
  (`app/diagrams/<kata>-<title>.svg`) and committed, so the deployed site never needs yappy.
- **In the app**, diagrams render in an interactive viewer: **pan/zoom**
  (wheel-zoom, drag-pan, reset, fullscreen) — crisp vector at any zoom (viewBox-based)
  — plus **step-through** (`‹ n/N ›`) that reveals nodes and edges one at a time in
  reading order.
- **In the PDF**, the same SVG is embedded inline as a vector.

## Run locally

```bash
cd app
python3 -m http.server 8000
# open http://localhost:8000
```

(It must be served over HTTP — `fetch()` and Pyodide don't work from `file://`.)

## Regenerate content after editing the tutorial

The canonical source is the per-kata Markdown tree in `content/`. After editing:

```bash
python3 scripts/extract_katas.py content app/katas.json
```

(or `bash scripts/build.sh` to also rebuild the assembled Markdown and the PDF).
The parser reads each `content/<phase>/*.md` file, splits it into ordered prose +
code blocks, groups by chapter and phase, and tags every Python cell as
**in-browser** or **run-locally**.

## Deploy to GitHub Pages (static)

The `app/` folder is self-contained. Either:

- Set **Settings → Pages → Source** to the branch and `/app` folder, **or**
- Copy the contents of `app/` to the root of a `gh-pages` branch and push.

Your site appears at `https://<user>.github.io/<repo>/`.

## How execution works

- **In-browser (Pyodide):** NumPy, pandas, scikit-learn, and matplotlib cells run
  directly in the browser. Matplotlib figures are captured and shown inline.
- **Run-locally cells:** PyTorch, TensorFlow, MCP servers, Ollama/LM Studio
  clients, and CLI scripts are badged **⚑ run locally** with a Copy button — they
  need a real Python environment (PyTorch-on-Pyodide is experimental).
- **Kernel model:** one Pyodide interpreter with a **per-chapter namespace** —
  run cells top-to-bottom and earlier definitions persist. **Reset kernel** clears
  everything.
- Edited code and per-kata progress are saved in `localStorage`.

## Content coverage

`214 katas` across `12 phases` · `80` in-browser code cells · `27` run-locally.

**Verified** (Node + Pyodide, real wall-clock): package loading (numpy/pandas/
scikit-learn/matplotlib) and matplotlib figure capture all work; **66 of 80**
in-browser cells run standalone-clean. The other 14 are inherent to the source,
not platform bugs:

- Illustrative fragments that quote a larger program (e.g. §8.1 estimator
  pseudocode, training-loop excerpts in §22) — not meant to run standalone; in the
  app they resolve if earlier cells in the chapter were run first.
- §9.6 uses `fetch_california_housing`, which needs a network dataset download
  Pyodide can't do — the kata's own `make_regression` fallback works.
- §17.5 has a pre-existing dimension mismatch in the tutorial (a `T=4` causal mask
  applied to a `3×3` scores array) — tracked in [ERRATA.md](ERRATA.md).

## Regenerating / extending

Edit the Markdown, re-run the extractor, refresh the browser. To change how cells
are classified (in-browser vs local), edit `LOCAL_PATTERNS` in
`scripts/extract_katas.py`.
