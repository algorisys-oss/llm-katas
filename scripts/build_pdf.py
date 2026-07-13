#!/usr/bin/env python3
"""Build a styled HTML from the tutorial Markdown (protecting LaTeX display math),
ready for headless-Chrome PDF printing with MathJax."""
import json
import re
import sys
from pathlib import Path

import markdown
from pygments.formatters import HtmlFormatter

SRC = Path(sys.argv[1])
OUT_HTML = Path(sys.argv[2])
APP = Path(__file__).resolve().parent.parent / "app"

text = SRC.read_text(encoding="utf-8")

# 0) Replace ```yappy diagram fences with the pre-rendered SVG (inline, vector) so
#    the PDF shows the diagram, not the DSL source. Resolve each SVG path from
#    katas.json (keyed by the diagram source) so the naming scheme lives in one place.
_src2svg = {}
try:
    _kd = json.loads((APP / "katas.json").read_text(encoding="utf-8"))
    def _collect(blocks):
        for b in blocks:
            if b.get("type") == "diagram":
                _src2svg[b["source"]] = b["svg"]
    for _p in _kd["phases"]:
        _collect(_p.get("overview_blocks", []))
        for _c in _p["chapters"]:
            _collect(_c.get("intro_blocks", []))
            for _k in _c["katas"]:
                _collect(_k.get("blocks", []))
except Exception:
    pass

def _diagram(m):
    source = m.group(1).rstrip("\n")
    svg_rel = _src2svg.get(source)
    title = (re.search(r"^title:\s*(.+)$", source, re.MULTILINE) or [None, None])[1]
    svg_file = (APP / svg_rel) if svg_rel else None
    if not svg_file or not svg_file.exists():
        return m.group(0)  # leave the fence as-is if not rendered yet
    svg = svg_file.read_text(encoding="utf-8")
    svg = re.sub(r'(<svg[^>]*?)\s(?:width|height)="[^"]*"', r"\1", svg)  # drop fixed size
    cap = f'<figcaption>{title}</figcaption>' if title else ""
    return f'\n\n<figure class="diagram-print">{cap}{svg}</figure>\n\n'

text = re.sub(r"^```(?:yappy|ysl)\n(.*?)^```", _diagram, text, flags=re.DOTALL | re.MULTILINE)

# 1) Protect block-level LaTeX display math \[ ... \] so Markdown doesn't mangle it.
math_blocks = []
def _stash(m):
    math_blocks.append(m.group(0))
    return f"\n\nMATHPLACEHOLDER{len(math_blocks) - 1}ENDMATH\n\n"

text = re.sub(r"^\\\[\n.*?\n\\\]$", _stash, text, flags=re.DOTALL | re.MULTILINE)

# 2) Markdown -> HTML body.
md = markdown.Markdown(
    extensions=["fenced_code", "tables", "codehilite", "sane_lists", "toc", "attr_list"],
    extension_configs={"codehilite": {"guess_lang": False, "css_class": "highlight"}},
)
body = md.convert(text)

# 3) Restore math placeholders (wrapping <p> around them from Markdown is fine).
def _restore(m):
    return math_blocks[int(m.group(1))]

body = re.sub(r"MATHPLACEHOLDER(\d+)ENDMATH", _restore, body)

pygments_css = HtmlFormatter(style="friendly").get_style_defs(".highlight")

html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Build a Tiny LLM from Scratch</title>
<script>
window.MathJax = {{
  tex: {{ displayMath: [['\\\\[', '\\\\]']], inlineMath: [['\\\\(', '\\\\)']] }},
  options: {{ skipHtmlTags: ['script','noscript','style','textarea','pre','code'] }},
  startup: {{ typeset: true }}
}};
</script>
<script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
<style>
{pygments_css}
@page {{ size: A4; margin: 20mm 18mm; }}
* {{ box-sizing: border-box; }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{
  font-family: "DejaVu Sans", system-ui, -apple-system, Arial, sans-serif;
  font-size: 10.5pt; line-height: 1.5; color: #1a1a1a; margin: 0;
}}
h1, h2, h3, h4 {{ color: #8e1f5c; font-weight: 700; line-height: 1.2; }}
h1 {{ font-size: 22pt; margin: 0 0 0.6em; padding-bottom: 0.2em;
      border-bottom: 2px solid #8e1f5c; page-break-before: always; page-break-after: avoid; }}
h1:first-of-type {{ page-break-before: avoid; font-size: 26pt; border: 0; margin-top: 1em; }}
h2 {{ font-size: 15pt; margin: 1.3em 0 0.5em; page-break-after: avoid; }}
h3 {{ font-size: 12.5pt; color: #444; margin: 1.1em 0 0.4em; page-break-after: avoid; }}
h4 {{ font-size: 11pt; color: #555; margin: 1em 0 0.3em; }}
p {{ margin: 0.5em 0; }}
a {{ color: #8e1f5c; text-decoration: none; }}
ul, ol {{ margin: 0.4em 0 0.6em; padding-left: 1.6em; }}
li {{ margin: 0.15em 0; }}
code {{ font-family: "DejaVu Sans Mono", "Courier New", monospace; font-size: 9pt; }}
p code, li code, td code {{ background: #f0eef2; padding: 0.5px 4px; border-radius: 3px; color: #8e1f5c; }}
pre {{ background: #f7f6f9; border: 1px solid #e5e0ea; border-left: 3px solid #8e1f5c;
       border-radius: 4px; padding: 10px 12px; overflow-x: auto; page-break-inside: avoid;
       font-size: 9pt; line-height: 1.4; }}
pre code {{ background: none; padding: 0; color: inherit; }}
table {{ border-collapse: collapse; margin: 0.8em 0; width: 100%; font-size: 9.5pt;
         page-break-inside: avoid; }}
th, td {{ border: 1px solid #d8d2de; padding: 5px 9px; text-align: left; vertical-align: top; }}
th {{ background: #f3eef5; color: #6a1746; font-weight: 700; }}
tr:nth-child(even) td {{ background: #faf9fb; }}
blockquote {{ margin: 0.8em 0; padding: 8px 14px; background: #f7f2f9;
              border-left: 4px solid #b26aa0; border-radius: 0 4px 4px 0; color: #3a2a38; }}
blockquote p {{ margin: 0.3em 0; }}
hr {{ border: 0; border-top: 1px solid #e0d8e6; margin: 1.4em 0; }}
mjx-container[display="true"] {{ margin: 0.7em 0; }}
figure.diagram-print {{ margin: 1.2em auto; text-align: center; page-break-inside: avoid; }}
figure.diagram-print figcaption {{ font-size: 10pt; color: #8e1f5c; font-weight: 700; margin-bottom: 0.4em; }}
figure.diagram-print svg {{ max-width: 100%; max-height: 460px; height: auto; }}
</style>
</head>
<body>
{body}
</body>
</html>
"""

OUT_HTML.write_text(html, encoding="utf-8")
print(f"HTML written: {OUT_HTML} ({len(html):,} bytes, {len(math_blocks)} math blocks)")
