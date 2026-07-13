"use strict";

// ------------------------------------------------------------------ state
const S = {
  data: null,
  pages: [],            // linear ordered list of renderable pages
  pageById: {},
  done: new Set(JSON.parse(localStorage.getItem("kata:done") || "[]")),
  current: null,
};

// Pyodide
let pyodide = null;
let outBuf = "";
const loadedPkgs = new Set();
let curKernelChapter = null;

// ------------------------------------------------------------------ helpers
const $ = (sel) => document.querySelector(sel);
const el = (tag, cls, html) => {
  const n = document.createElement(tag);
  if (cls) n.className = cls;
  if (html != null) n.innerHTML = html;
  return n;
};
const escapeHtml = (s) =>
  s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const slugify = (s) =>
  (s || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "item";
const saveDone = () => localStorage.setItem("kata:done", JSON.stringify([...S.done]));
const setKernel = (state, text) => {
  const p = $("#kernel-status");
  p.className = "pill pill-" + state;
  p.textContent = "kernel: " + (text || state);
};

// ------------------------------------------------------------------ build page list
function buildPages(data) {
  const pages = [];
  const pushPage = (p) => { pages.push(p); S.pageById[p.pid] = p; return p; };

  for (const phase of data.phases) {
    if (phase.overview_blocks && phase.overview_blocks.length) {
      phase._page = pushPage({
        pid: phase.id, kind: "phase", phaseId: phase.id,
        chapterKey: phase.id, phaseTitle: phase.title, chapterTitle: "",
        title: phase.title, subtitle: "Overview", runtime: "reading",
        blocks: phase.overview_blocks,
      });
    }
    for (const chapter of phase.chapters) {
      if (chapter.intro_blocks && chapter.intro_blocks.length) {
        chapter._page = pushPage({
          pid: chapter.id + "-" + slugify(chapter.title), kind: "chapter", phaseId: phase.id,
          chapterKey: chapter.id, phaseTitle: phase.title,
          chapterTitle: chapter.number + ". " + chapter.title,
          title: chapter.number + ". " + chapter.title, subtitle: "Overview",
          runtime: "reading", blocks: chapter.intro_blocks,
        });
      }
      for (const kata of chapter.katas) {
        kata._page = pushPage({
          pid: kata.id + "-" + slugify(kata.title), kind: "kata", phaseId: phase.id, chapterKey: chapter.id,
          phaseTitle: phase.title, chapterTitle: chapter.number + ". " + chapter.title,
          title: kata.number + " " + kata.title, subtitle: "",
          runtime: kata.runtime, blocks: kata.blocks,
        });
      }
    }
  }
  return pages;
}

// ------------------------------------------------------------------ sidebar
function buildSidebar(data) {
  const nav = $("#nav");
  nav.innerHTML = "";
  for (const phase of data.phases) {
    const pd = el("details", "phase");
    pd.open = phase.id.startsWith("phase-0") || phase.id === "intro";
    const sum = el("summary", null, phase.title);
    pd.appendChild(sum);

    const addLink = (page) => {
      const a = el("a", "kata-link");
      a.href = "#" + encodeURIComponent(page.pid);
      a.dataset.pid = page.pid;
      const rtIcon = { pyodide: "▶", local: "⚑", mixed: "▶", reading: "" }[page.runtime] || "";
      a.innerHTML =
        `<span class="num">${page.subtitle === "Overview" ? "◆" : (page.title.split(" ")[0])}</span>` +
        `<span class="txt">${escapeHtml(page.subtitle === "Overview" ? "Overview" : page.title.split(" ").slice(1).join(" "))}</span>` +
        `<span class="rt">${S.done.has(page.pid) ? '<span class="done">✓</span>' : rtIcon}</span>`;
      return a;
    };

    if (phase._page) pd.appendChild(addLink(phase._page));

    for (const chapter of phase.chapters) {
      const cd = el("details", "chapter");
      cd.appendChild(el("summary", null, escapeHtml(chapter.number + ". " + chapter.title)));
      if (chapter._page) cd.appendChild(addLink(chapter._page));
      for (const kata of chapter.katas) cd.appendChild(addLink(kata._page));
      pd.appendChild(cd);
    }
    nav.appendChild(pd);
  }
  updateProgress();
}

function updateProgress() {
  const total = S.pages.length;
  const done = S.pages.filter((p) => S.done.has(p.pid)).length;
  $("#progress-fill").style.width = (total ? (done / total * 100) : 0) + "%";
  $("#progress-label").textContent = `${done} / ${total} done`;
}

// ------------------------------------------------------------------ render page
function renderPage(pid) {
  const page = S.pageById[pid];
  if (!page) return;
  S.current = page;
  localStorage.setItem("kata:last", pid);

  // sidebar active + open ancestors
  document.querySelectorAll(".kata-link.active").forEach((a) => a.classList.remove("active"));
  const link = document.querySelector(`.kata-link[data-pid="${CSS.escape(pid)}"]`);
  if (link) {
    link.classList.add("active");
    let p = link.parentElement;
    while (p) { if (p.tagName === "DETAILS") p.open = true; p = p.parentElement; }
    link.scrollIntoView({ block: "nearest" });
  }

  $("#crumb").innerHTML = `${escapeHtml(page.phaseTitle)} ${page.chapterTitle ? "· <b>" + escapeHtml(page.chapterTitle) + "</b>" : ""}`;
  $("#complete-check").checked = S.done.has(pid);

  const content = $("#content");
  content.innerHTML = "";

  const head = el("div", "kata-head");
  const rtLabel = { pyodide: "runnable in browser", local: "run locally", mixed: "partly in browser", reading: "reading" }[page.runtime];
  head.appendChild(el("h1", null, escapeHtml(page.title)));
  head.appendChild(el("span", "runtime-tag rt-" + page.runtime, rtLabel));
  content.appendChild(head);

  const pendingEditors = [];
  page.blocks.forEach((b, idx) => {
    if (b.type === "prose") {
      content.appendChild(el("div", "prose", b.html));
    } else if (b.type === "static-code") {
      const wrap = el("div", "static-code");
      wrap.appendChild(el("pre", null, `<code>${escapeHtml(b.source)}</code>`));
      content.appendChild(wrap);
    } else if (b.type === "diagram") {
      content.appendChild(mountDiagram(b));
    } else if (b.type === "code") {
      const cell = el("div", "cell");
      const bar = el("div", "cell-bar");
      bar.appendChild(el("span", "label", "python"));
      bar.appendChild(el("span", "spacer"));
      if (b.runtime === "pyodide") {
        const runBtn = el("button", "run", "▶ Run");
        bar.appendChild(runBtn);
        cell._runBtn = runBtn;
      } else {
        const copyBtn = el("button", null, "Copy");
        copyBtn.onclick = () => navigator.clipboard.writeText(cell._editor.getValue());
        bar.appendChild(copyBtn);
      }
      cell.appendChild(bar);
      if (b.runtime === "local") {
        cell.appendChild(el("div", "local-note", `⚑ ${escapeHtml(b.reason || "needs a full local Python")} — copy and run in your own environment`));
      }
      const edHost = el("div");
      cell.appendChild(edHost);
      const out = el("div", "cell-out");
      cell.appendChild(out);
      content.appendChild(cell);
      pendingEditors.push({ cell, edHost, out, block: b, idx, chapterKey: page.chapterKey, pid });
    }
  });

  // instantiate editors after DOM is in place
  for (const pe of pendingEditors) {
    const key = `kata:code:${pe.pid}:${pe.idx}`;
    const saved = localStorage.getItem(key);
    const editor = CodeMirror(pe.edHost, {
      value: saved != null ? saved : pe.block.source,
      mode: "python",
      lineNumbers: true,
      readOnly: pe.block.runtime === "local" ? "nocursor" : false,
      viewportMargin: Infinity,
      indentUnit: 4,
    });
    editor.on("change", () => localStorage.setItem(key, editor.getValue()));
    pe.cell._editor = editor;
    if (pe.cell._runBtn) {
      pe.cell._runBtn.onclick = () => runCell(editor, pe.out, pe.chapterKey, pe.cell._runBtn);
    }
  }

  typesetMath(content);

  updatePager();
  content.parentElement.scrollTop = 0;
  content.scrollTop = 0;
}

// Typeset LaTeX once MathJax is ready. MathJax loads async from a CDN, so the
// first renderPage() often runs before it exists — retry until startup resolves.
function typesetMath(node) {
  const mj = window.MathJax;
  if (mj && mj.startup && mj.startup.promise) {
    mj.startup.promise.then(() => mj.typesetPromise([node])).catch(() => {});
  } else if (mj && mj.typesetPromise) {
    mj.typesetPromise([node]).catch(() => {});
  } else {
    setTimeout(() => typesetMath(node), 150);
  }
}

// ------------------------------------------------------------------ diagram viewer (pan/zoom)
// Pan/zoom by mutating the SVG's own viewBox, so it stays crisp vector at any
// zoom (CSS transform:scale would rasterize the layer and pixelate).
function mountDiagram(block) {
  const fig = el("figure", "diagram");
  const bar = el("div", "diagram-bar");
  if (block.title) bar.appendChild(el("span", "diagram-title", escapeHtml(block.title)));
  bar.appendChild(el("span", "spacer"));
  bar.innerHTML += `<button data-a="stepback" title="Reveal previous">‹</button>` +
    `<span class="diagram-step" title="Reveal one step at a time">steps</span>` +
    `<button data-a="stepfwd" title="Reveal next">›</button>` +
    `<span class="diagram-sep"></span>` +
    `<button data-a="out" title="Zoom out">−</button>` +
    `<button data-a="in" title="Zoom in">+</button>` +
    `<button data-a="reset" title="Reset view">reset</button>` +
    `<button data-a="full" title="Fullscreen">⤢</button>`;
  const stepLabel = bar.querySelector(".diagram-step");
  const viewport = el("div", "diagram-viewport");
  fig.appendChild(bar);
  fig.appendChild(viewport);

  let svgEl = null, view = null, initial = null, content = null;
  let units = [], stepMode = false, stepIdx = 0;
  const applyView = () => {
    if (svgEl && view) svgEl.setAttribute("viewBox", `${view.x} ${view.y} ${view.w} ${view.h}`);
  };

  // Reveal units = the content group's child groups (nodes + edges), ordered
  // top-to-bottom by vertical center — so a flow reveals in reading order.
  const collectUnits = () => {
    const root = svgEl && svgEl.querySelector(":scope > g");
    if (!root) return;
    units = Array.from(root.children).filter((el) => el.tagName.toLowerCase() === "g");
    units.forEach((u) => { try { const b = u.getBBox(); u._yc = b.y + b.height / 2; } catch (_) { u._yc = 0; } });
    units.sort((a, b) => a._yc - b._yc);
  };
  const applySteps = () => {
    units.forEach((u, i) => { u.style.visibility = (!stepMode || i <= stepIdx) ? "visible" : "hidden"; });
    stepLabel.textContent = stepMode ? `${stepIdx + 1} / ${units.length}` : "steps";
    fig.classList.toggle("stepping", stepMode);
  };
  const stepFwd = () => {
    if (!units.length) return;
    if (!stepMode) { stepMode = true; stepIdx = 0; }
    else if (stepIdx < units.length - 1) stepIdx++;
    else stepMode = false;
    applySteps();
  };
  const stepBack = () => {
    if (!stepMode) return;
    if (stepIdx > 0) stepIdx--; else stepMode = false;
    applySteps();
  };
  const showAll = () => { stepMode = false; applySteps(); };

  fetch(block.svg)
    .then((r) => (r.ok ? r.text() : Promise.reject(new Error("missing"))))
    .then((svg) => {
      viewport.innerHTML = svg;
      svgEl = viewport.querySelector("svg");
      if (!svgEl) throw new Error("no svg");
      const vb = (svgEl.getAttribute("viewBox") || "0 0 300 300").split(/\s+/).map(Number);
      content = { x: vb[0], y: vb[1], w: vb[2] || 300, h: vb[3] || 300 };
      svgEl.setAttribute("preserveAspectRatio", "xMidYMid meet");
      svgEl.removeAttribute("width"); svgEl.removeAttribute("height");
      svgEl.style.width = "100%"; svgEl.style.height = "100%"; svgEl.style.display = "block";
      // Default: the whole diagram visible (contain). `meet` fits it centered;
      // zoom/pan (via viewBox) let the reader get closer — crisp at any scale.
      initial = { ...content };
      view = { ...initial };
      applyView();
      collectUnits();
    })
    .catch(() => {
      viewport.innerHTML = `<pre class="diagram-missing">diagram not rendered yet — run:\n  node scripts/render_diagrams.mjs\n\n${escapeHtml(block.source || "")}</pre>`;
    });

  // factor > 1 zooms in (shrinks the viewBox) around a client point
  const zoomAt = (clientX, clientY, factor) => {
    if (!view) return;
    const rect = viewport.getBoundingClientRect();
    const px = (clientX - rect.left) / rect.width, py = (clientY - rect.top) / rect.height;
    const sx = view.x + px * view.w, sy = view.y + py * view.h;
    let nw = view.w / factor;
    nw = Math.min(initial.w * 4, Math.max(initial.w / 8, nw));
    const nh = view.h * (nw / view.w);
    view.w = nw; view.h = nh; view.x = sx - px * nw; view.y = sy - py * nh;
    applyView();
  };

  viewport.addEventListener("wheel", (e) => {
    e.preventDefault();
    zoomAt(e.clientX, e.clientY, e.deltaY < 0 ? 1.12 : 1 / 1.12);
  }, { passive: false });

  let dragging = false, lx = 0, ly = 0;
  viewport.addEventListener("pointerdown", (e) => {
    if (!view) return;
    dragging = true; lx = e.clientX; ly = e.clientY;
    viewport.setPointerCapture(e.pointerId); viewport.classList.add("grabbing");
  });
  viewport.addEventListener("pointermove", (e) => {
    if (!dragging || !view) return;
    const rect = viewport.getBoundingClientRect();
    view.x -= (e.clientX - lx) * (view.w / rect.width);
    view.y -= (e.clientY - ly) * (view.h / rect.height);
    lx = e.clientX; ly = e.clientY; applyView();
  });
  const endDrag = () => { dragging = false; viewport.classList.remove("grabbing"); };
  viewport.addEventListener("pointerup", endDrag);
  viewport.addEventListener("pointercancel", endDrag);

  bar.addEventListener("click", (e) => {
    const a = e.target.dataset.a;
    if (!a) return;
    if (a === "stepfwd") stepFwd();
    else if (a === "stepback") stepBack();
    else if (a === "reset") { showAll(); if (initial) { view = { ...initial }; applyView(); } }
    else if (a === "full") { if (fig.requestFullscreen) fig.requestFullscreen().catch(() => {}); }
    else {
      const rect = viewport.getBoundingClientRect();
      zoomAt(rect.left + rect.width / 2, rect.top + rect.height / 2, a === "in" ? 1.25 : 1 / 1.25);
    }
  });
  return fig;
}

// ------------------------------------------------------------------ pyodide execution
async function ensurePyodide() {
  if (pyodide) return pyodide;
  setKernel("loading", "loading…");
  pyodide = await loadPyodide();
  pyodide.setStdout({ batched: (s) => { outBuf += s; } });
  pyodide.setStderr({ batched: (s) => { outBuf += s; } });
  // Katas save plots/artifacts under models/ and data/ (matches the tutorial's
  // project layout); create them in the in-memory FS so savefig() etc. work.
  await pyodide.runPythonAsync("import os\nfor _d in ('models', 'data'):\n    os.makedirs(_d, exist_ok=True)\n");
  setKernel("ready");
  return pyodide;
}

async function ensurePkgs(source) {
  // Pyodide resolves import names (numpy, pandas, sklearn->scikit-learn, matplotlib…)
  // to distribution packages and loads any that are missing.
  setKernel("loading", "loading packages…");
  await pyodide.loadPackagesFromImports(source, {
    messageCallback: () => {},
    errorCallback: () => {},
  });
  if (/matplotlib|pyplot/.test(source) && !loadedPkgs.has("matplotlib")) {
    loadedPkgs.add("matplotlib");
    await pyodide.runPythonAsync("import matplotlib; matplotlib.use('AGG')");
  }
}

function maybeResetKernel(chapterKey) {
  if (curKernelChapter !== null && curKernelChapter !== chapterKey) {
    return clearUserGlobals();
  }
  curKernelChapter = chapterKey;
}

async function clearUserGlobals() {
  if (!pyodide) return;
  await pyodide.runPythonAsync(
    "for _n in [n for n in list(globals()) if not n.startswith('_')]:\n    del globals()[_n]\n"
  );
  curKernelChapter = null;
}

async function captureFigures() {
  const py = [
    "import sys as _sys",
    "_imgs = []",
    "if 'matplotlib.pyplot' in _sys.modules:",
    "    import matplotlib.pyplot as _plt, io as _io, base64 as _b64",
    "    for _num in _plt.get_fignums():",
    "        _fig = _plt.figure(_num)",
    "        _buf = _io.BytesIO()",
    "        _fig.savefig(_buf, format='png', dpi=110, bbox_inches='tight')",
    "        _buf.seek(0)",
    "        _imgs.append(_b64.b64encode(_buf.read()).decode())",
    "    _plt.close('all')",
    "_imgs",
  ].join("\n");
  const res = await pyodide.runPythonAsync(py);
  const arr = res.toJs();
  res.destroy();
  return arr;
}

async function runCell(editor, outEl, chapterKey, btn) {
  const src = editor.getValue();
  if (btn) { btn.disabled = true; btn.textContent = "…"; }
  try {
    await ensurePyodide();
    await maybeResetKernel(chapterKey);
    curKernelChapter = chapterKey;
    await ensurePkgs(src);
    setKernel("running", "running");
    outBuf = "";
    let errored = false;
    try {
      await pyodide.runPythonAsync(src);
    } catch (e) {
      outBuf += (outBuf ? "\n" : "") + String(e.message || e);
      errored = true;
    }
    let imgs = [];
    if (loadedPkgs.has("matplotlib")) {
      try { imgs = await captureFigures(); } catch (_) {}
    }
    renderOutput(outEl, outBuf, errored, imgs);
    setKernel("ready");
  } catch (e) {
    renderOutput(outEl, "Runtime error: " + (e.message || e), true, []);
    setKernel("ready");
  } finally {
    if (btn) { btn.disabled = false; btn.textContent = "▶ Run"; }
  }
}

function renderOutput(outEl, text, errored, imgs) {
  outEl.innerHTML = "";
  const trimmed = (text || "").replace(/\n+$/, "");
  if (trimmed) {
    const pre = el("pre", errored ? "err" : null, escapeHtml(trimmed));
    outEl.appendChild(pre);
  } else if (!imgs.length) {
    outEl.appendChild(el("pre", null, "<span style='color:var(--muted)'>(ran with no output)</span>"));
  }
  for (const b64 of imgs) {
    const img = new Image();
    img.src = "data:image/png;base64," + b64;
    outEl.appendChild(img);
  }
}

// ------------------------------------------------------------------ pager & routing
function updatePager() {
  const i = S.pages.indexOf(S.current);
  $("#prev-page").disabled = i <= 0;
  $("#next-page").disabled = i >= S.pages.length - 1;
}
function go(delta) {
  const i = S.pages.indexOf(S.current);
  const j = i + delta;
  if (j >= 0 && j < S.pages.length) location.hash = "#" + encodeURIComponent(S.pages[j].pid);
}
function onHashChange() {
  const pid = decodeURIComponent(location.hash.slice(1));
  if (pid && S.pageById[pid]) renderPage(pid);
  else if (S.pages.length) renderPage(S.pages[0].pid);
}

// ------------------------------------------------------------------ search
function filterNav(q) {
  q = q.trim().toLowerCase();
  document.querySelectorAll(".chapter").forEach((cd) => {
    let anyVisible = false;
    cd.querySelectorAll(".kata-link").forEach((a) => {
      const match = !q || a.textContent.toLowerCase().includes(q);
      a.style.display = match ? "" : "none";
      if (match) anyVisible = true;
    });
    cd.style.display = anyVisible ? "" : "none";
    if (q && anyVisible) cd.open = true;
  });
  document.querySelectorAll(".phase").forEach((pd) => {
    const anyChapter = [...pd.querySelectorAll(".chapter")].some((c) => c.style.display !== "none");
    const anyDirect = [...pd.children].some((c) => c.classList && c.classList.contains("kata-link") && c.style.display !== "none");
    pd.style.display = anyChapter || anyDirect || !q ? "" : "none";
    if (q && (anyChapter || anyDirect)) pd.open = true;
  });
}

// ------------------------------------------------------------------ theme
function applyTheme(t) {
  document.documentElement.dataset.theme = t;
  localStorage.setItem("kata:theme", t);
}

// ------------------------------------------------------------------ init
async function init() {
  applyTheme(localStorage.getItem("kata:theme") ||
    (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));

  const res = await fetch("katas.json");
  S.data = await res.json();
  S.pages = buildPages(S.data);
  buildSidebar(S.data);

  const c = S.data.meta.counts;
  $(".brand-sub").textContent = `${c.katas} katas · ${c.code_pyodide} runnable in-browser`;

  $("#search").addEventListener("input", (e) => filterNav(e.target.value));
  $("#prev-page").onclick = () => go(-1);
  $("#next-page").onclick = () => go(1);
  $("#complete-check").onchange = (e) => {
    if (e.target.checked) S.done.add(S.current.pid); else S.done.delete(S.current.pid);
    saveDone(); updateProgress();
    const link = document.querySelector(`.kata-link[data-pid="${CSS.escape(S.current.pid)}"] .rt`);
    if (link) link.innerHTML = S.done.has(S.current.pid) ? '<span class="done">✓</span>' : "";
  };
  $("#reset-kernel").onclick = async () => { await clearUserGlobals(); setKernel("ready", "reset"); };
  $("#theme-toggle").onclick = () =>
    applyTheme(document.documentElement.dataset.theme === "dark" ? "light" : "dark");
  $("#menu-toggle").onclick = () => $("#sidebar").classList.toggle("open");

  window.addEventListener("hashchange", onHashChange);

  const st = new URLSearchParams(location.search).get("selftest");
  if (st) {
    const want = st === "1" ? "5-1" : st;
    const page = S.pageById[want] ||
      S.pages.find((p) => p.pid === want || p.pid.startsWith(want + "-")) || S.pages[0];
    renderPage(page.pid);
    runSelfTest();
    return;
  }

  const start = location.hash.slice(1) ? decodeURIComponent(location.hash.slice(1)) : localStorage.getItem("kata:last");
  if (start && S.pageById[start]) renderPage(start);
  else renderPage(S.pages[0].pid);
}

// Headless self-test: click the first in-browser Run button and record output.
async function runSelfTest() {
  const mark = (s) => {
    document.body.setAttribute("data-selftest", s);
    const d = el("div"); d.id = "selftest-result"; d.textContent = s;
    document.body.appendChild(d);
  };
  await new Promise((r) => setTimeout(r, 50));
  const btn = document.querySelector(".cell .run");
  if (!btn) return mark("NO_RUN_BUTTON");
  btn.click();
  for (let i = 0; i < 900; i++) {
    const pre = document.querySelector(".cell-out pre");
    if (pre && pre.textContent.trim()) {
      return mark("OK :: " + pre.textContent.trim().replace(/\s+/g, " ").slice(0, 200));
    }
    await new Promise((r) => setTimeout(r, 100));
  }
  mark("TIMEOUT");
}

init().catch((e) => {
  $("#content").innerHTML = `<div class="loading">Failed to load: ${escapeHtml(String(e))}<br><br>Are you serving this over http? Run <code>python3 -m http.server</code> in the <code>app/</code> folder.</div>`;
});
