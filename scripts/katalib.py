"""Shared helpers for the per-kata content tree.

Content layout (canonical source):
  content/<PP-phase-slug>/00-overview.md          kind: phase | intro
  content/<PP-phase-slug>/<CC>-00-<slug>.md        kind: chapter (chapter intro)
  content/<PP-phase-slug>/<CC>-<SS>-<slug>.md       kind: kata

Each file is `--- frontmatter --- \n <body-verbatim>`. Body is stored exactly as
it appears between headings in the source, so the tree round-trips losslessly.
"""
from __future__ import annotations

import os
import re


def slugify(s: str) -> str:
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-") or "item"


def dump_frontmatter(meta: dict) -> str:
    lines = ["---"]
    for k, v in meta.items():
        if isinstance(v, str):
            vv = v.replace("\\", "\\\\").replace('"', '\\"')
            lines.append(f'{k}: "{vv}"')
        else:
            lines.append(f"{k}: {v}")
    lines.append("---")
    return "\n".join(lines) + "\n"


def parse_file(path: str) -> tuple[dict, str]:
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---\n"):
        return {}, text
    end = text.index("\n---\n", 4)          # first fence-close after the opener
    fm_block = text[4:end]
    body = text[end + 5:]
    meta: dict = {}
    for line in fm_block.split("\n"):
        if not line.strip():
            continue
        k, _, v = line.partition(":")
        k, v = k.strip(), v.strip()
        if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
            v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
        meta[k] = v
    return meta, body


def build_tree(content_dir: str) -> list[dict]:
    """Reconstruct the phase -> chapter -> kata tree from content/ files."""
    phases: list[dict] = []
    for phase_dir in sorted(os.listdir(content_dir)):
        pdir = os.path.join(content_dir, phase_dir)
        if not os.path.isdir(pdir):
            continue
        phase: dict | None = None
        chapters_by_num: dict[str, dict] = {}
        for fn in sorted(f for f in os.listdir(pdir) if f.endswith(".md")):
            meta, body = parse_file(os.path.join(pdir, fn))
            kind = meta.get("kind")
            if kind in ("phase", "intro"):
                phase = {
                    "id": meta["id"], "title": meta.get("title", ""), "kind": kind,
                    "overview_body": body, "chapters": [], "dir": phase_dir,
                }
            elif kind == "chapter":
                ch = {
                    "id": meta["id"], "number": meta["number"], "title": meta["title"],
                    "intro_body": body, "katas": [],
                }
                (phase["chapters"]).append(ch)
                chapters_by_num[meta["number"]] = ch
            elif kind == "kata":
                cnum = meta["chapter"]
                ch = chapters_by_num.get(cnum)
                if ch is None:
                    ch = {
                        "id": "ch-" + cnum, "number": cnum,
                        "title": meta.get("chapter_title", ""), "intro_body": "", "katas": [],
                    }
                    phase["chapters"].append(ch)
                    chapters_by_num[cnum] = ch
                ch["katas"].append({
                    "id": meta["id"], "number": meta["number"],
                    "title": meta["title"], "body": body,
                })
        if phase is not None:
            phases.append(phase)
    return phases


def assemble_markdown(phases: list[dict]) -> str:
    """Rebuild the single-file tutorial Markdown from the tree (headers + bodies)."""
    parts: list[str] = []
    for ph in phases:
        if ph["kind"] == "intro":
            parts.append(ph["overview_body"])            # front matter carries its own H1
        else:
            parts.append(f"# {ph['title']}" + "\n" + ph["overview_body"])
        for ch in ph["chapters"]:
            parts.append(f"# {ch['number']}. {ch['title']}" + "\n" + ch["intro_body"])
            for k in ch["katas"]:
                parts.append(f"## {k['number']} {k['title']}" + "\n" + k["body"])
    return "".join(parts)
