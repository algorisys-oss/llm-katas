#!/usr/bin/env python3
"""Build app/katas.json from the per-kata content tree.

    python3 scripts/extract_katas.py content app/katas.json

Reads content/<phase>/*.md (canonical source), splits each section into ordered
prose/code blocks, tags every Python cell runtime = "pyodide" (in-browser) or
"local" (torch / tensorflow / network / CLI / mcp), and emits one JSON bundle.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import markdown

from katalib import build_tree, slugify


def name_diagrams(blocks: list[dict], prefix: str):
    """Assign chapter-based SVG filenames to diagram blocks: <container-id>-<title>."""
    seen: dict[str, int] = {}
    for b in blocks:
        if b.get("type") != "diagram":
            continue
        base = slugify(b.get("title", "")) or "diagram"
        name = f"{prefix}-{base}"
        seen[name] = seen.get(name, 0) + 1
        if seen[name] > 1:
            name = f"{name}-{seen[name]}"
        b["svg"] = f"diagrams/{name}.svg"

CONTENT = sys.argv[1] if len(sys.argv) > 1 else "content"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("app/katas.json")


# ---------------------------------------------------------------- markdown -> HTML
def render_prose(md_text: str) -> str:
    """Render a prose segment to HTML, protecting LaTeX display math from Markdown."""
    md_text = md_text.strip("\n")
    if not md_text.strip():
        return ""
    math: list[str] = []

    def stash(m):
        math.append(m.group(0))
        return f"\n\nMATHPH{len(math) - 1}ENDPH\n\n"

    protected = re.sub(r"^\\\[\n.*?\n\\\]$", stash, md_text, flags=re.DOTALL | re.MULTILINE)
    md = markdown.Markdown(
        extensions=["tables", "sane_lists", "attr_list", "md_in_html"],
    )
    html = md.convert(protected)
    html = re.sub(r"MATHPH(\d+)ENDPH", lambda m: math[int(m.group(1))], html)
    return html


# ---------------------------------------------------------------- runtime detection
LOCAL_PATTERNS = [
    # PyTorch / TensorFlow — imports AND usage (continuation fragments share a
    # kernel with an earlier import-bearing cell, so tag usage as local too).
    r"\bimport\s+torch\b", r"\bfrom\s+torch\b", r"\btorch\b", r"\bnn\.",
    r"\.backward\(", r"\boptimizer\.", r"F\.cross_entropy", r"@torch",
    r"\bimport\s+tensorflow\b", r"\bfrom\s+tensorflow\b", r"tensorflow\s+as\s+tf",
    r"\bimport\s+tf\b", r"\btf\.", r"GradientTape", r"tape\.gradient", r"\bkeras\b",
    # MCP / A2A / networked / CLI / serialization.
    r"FastMCP", r"mcp\.server", r"\bimport\s+mcp\b",
    r"\bimport\s+urllib\b", r"\bimport\s+requests\b", r"http://", r"https://",
    r"\bimport\s+argparse\b", r"\bimport\s+subprocess\b", r"\bimport\s+joblib\b",
    r"\bollama\b", r"\bimport\s+socket\b",
]
LOCAL_RE = re.compile("|".join(LOCAL_PATTERNS))

PKG_MAP = [
    (re.compile(r"\bimport\s+pandas\b|\bfrom\s+pandas\b"), "pandas"),
    (re.compile(r"\bimport\s+sklearn\b|\bfrom\s+sklearn\b"), "scikit-learn"),
    (re.compile(r"\bimport\s+matplotlib\b|\bfrom\s+matplotlib\b|\bpyplot\b"), "matplotlib"),
]


def classify_code(source: str) -> tuple[str, list[str]]:
    if LOCAL_RE.search(source):
        return "local", []
    pkgs = [name for rx, name in PKG_MAP if rx.search(source)]
    return "pyodide", pkgs


def local_reason(source: str) -> str:
    if re.search(r"torch", source):
        return "uses PyTorch"
    if re.search(r"tensorflow|\btf\b", source):
        return "uses TensorFlow"
    if re.search(r"FastMCP|mcp", source):
        return "MCP server"
    if re.search(r"urllib|requests|http", source):
        return "needs network / a local model server"
    if re.search(r"argparse", source):
        return "command-line script"
    if re.search(r"subprocess", source):
        return "spawns a subprocess"
    if re.search(r"joblib", source):
        return "reads/writes model files"
    return "needs a full local Python"


# ---------------------------------------------------------------- block splitting
FENCE_RE = re.compile(r"^```([\w-]*)\n(.*?)^```", re.DOTALL | re.MULTILINE)


def split_blocks(body: str) -> list[dict]:
    blocks: list[dict] = []
    pos = 0
    for m in FENCE_RE.finditer(body):
        prose = body[pos:m.start()]
        html = render_prose(prose)
        if html:
            blocks.append({"type": "prose", "html": html})
        lang = (m.group(1) or "").lower()
        source = m.group(2).rstrip("\n")
        if lang == "python":
            runtime, pkgs = classify_code(source)
            blk = {"type": "code", "lang": "python", "source": source, "runtime": runtime}
            if runtime == "pyodide" and pkgs:
                blk["packages"] = pkgs
            if runtime == "local":
                blk["reason"] = local_reason(source)
            blocks.append(blk)
        elif lang in ("yappy", "ysl"):
            # A yappydraw diagram. The SVG filename is assigned per container
            # (chapter/section) by name_diagrams() below, so render_diagrams.mjs
            # and the app agree without a hash.
            title = None
            m_title = re.search(r"^title:\s*(.+)$", source, re.MULTILINE)
            if m_title:
                title = m_title.group(1).strip()
            blocks.append({
                "type": "diagram", "source": source,
                **({"title": title} if title else {}),
            })
        else:
            blocks.append({"type": "static-code", "lang": lang or "text", "source": source})
        pos = m.end()
    tail = render_prose(body[pos:])
    if tail:
        blocks.append({"type": "prose", "html": tail})
    return blocks


# A "fresh start" cell re-imports its own scientific-Python deps, so it runs in the
# browser even if an earlier cell in the chapter used PyTorch/TensorFlow.
FRESH_RE = re.compile(
    r"^(?:import (?:numpy|pandas|math|matplotlib|statistics|random|json|re|"
    r"itertools|collections|dataclasses|time)\b|from (?:sklearn|matplotlib|"
    r"dataclasses|collections)\b)",
    re.MULTILINE,
)


def apply_chapter_taint(code_blocks: list[dict]):
    """A PyTorch/TensorFlow cell 'taints' the chapter kernel: later continuation
    cells that don't re-import their own deps also need a local runtime."""
    tainted = False
    for b in code_blocks:
        if b["runtime"] == "local":
            tainted = True
        elif FRESH_RE.search(b["source"]):
            tainted = False
        elif tainted:
            b["runtime"] = "local"
            b.setdefault("reason", "continues a PyTorch/TensorFlow example above")
            b.pop("packages", None)


# ---------------------------------------------------------------- build from content/
counts = {"phases": 0, "chapters": 0, "katas": 0, "code_pyodide": 0, "code_local": 0}
out_phases: list[dict] = []

for phase in build_tree(CONTENT):
    ov_body = phase["overview_body"]
    if phase["kind"] == "intro":
        # Demote the document H1 title to H2 so it doesn't read as a chapter.
        ov_body = re.sub(r"(?m)^# ", "## ", ov_body)

    out_phase = {"id": phase["id"], "title": phase["title"], "chapters": []}
    if ov_body.strip():
        out_phase["overview_blocks"] = split_blocks(ov_body)
        name_diagrams(out_phase["overview_blocks"], phase["id"])

    for ch in phase["chapters"]:
        out_ch = {"id": ch["id"], "number": ch["number"], "title": ch["title"], "katas": []}
        out_ch["intro_blocks"] = split_blocks(ch["intro_body"]) if ch["intro_body"].strip() else []
        name_diagrams(out_ch["intro_blocks"], ch["id"])
        for kata in ch["katas"]:
            kata_blocks = split_blocks(kata["body"]) if kata["body"].strip() else []
            name_diagrams(kata_blocks, kata["id"])
            out_ch["katas"].append({
                "id": kata["id"], "number": kata["number"], "title": kata["title"],
                "blocks": kata_blocks,
            })
        out_phase["chapters"].append(out_ch)

    # chapter-level taint pass over all code blocks in reading order
    for out_ch in out_phase["chapters"]:
        chapter_code = [b for b in out_ch["intro_blocks"] if b["type"] == "code"]
        for kata in out_ch["katas"]:
            chapter_code += [b for b in kata["blocks"] if b["type"] == "code"]
        apply_chapter_taint(chapter_code)
        for kata in out_ch["katas"]:
            runtimes = {b["runtime"] for b in kata["blocks"] if b["type"] == "code"}
            if not runtimes:
                kata["runtime"] = "reading"
            elif runtimes == {"pyodide"}:
                kata["runtime"] = "pyodide"
            elif "pyodide" in runtimes:
                kata["runtime"] = "mixed"
            else:
                kata["runtime"] = "local"
            counts["katas"] += 1
        for b in chapter_code:
            counts["code_pyodide" if b["runtime"] == "pyodide" else "code_local"] += 1
        counts["chapters"] += 1

    out_phases.append(out_phase)
    counts["phases"] += 1

# Drop empty phases (a phase header with no content and no chapters).
out_phases = [p for p in out_phases if p["chapters"] or p.get("overview_blocks")]

out = {
    "meta": {
        "title": "AI/ML Using Socratic Teaching",
        "subtitle": "From NumPy to Tiny LLMs and agentic systems",
        "source": "content/",
        "counts": counts,
    },
    "phases": out_phases,
}

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Wrote {OUT}")
print(json.dumps(counts, indent=2))
