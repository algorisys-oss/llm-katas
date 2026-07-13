#!/usr/bin/env python3
"""One-time migration: explode the monolith tutorial into per-kata Markdown files.

    python3 scripts/split_katas.py ai-ml-using-socratic-teaching.md content

Produces content/<PP-phase-slug>/{00-overview,CC-00-chapter,CC-SS-kata}.md with
YAML frontmatter. Bodies are stored verbatim so `assemble.py` reproduces the
source byte-for-byte.
"""
from __future__ import annotations

import os
import re
import sys

from katalib import dump_frontmatter, slugify

SRC = sys.argv[1] if len(sys.argv) > 1 else "ai-ml-using-socratic-teaching.md"
OUT = sys.argv[2] if len(sys.argv) > 2 else "content"

text = open(SRC, encoding="utf-8").read()
lines = text.split("\n")

# character offset of each line start
offs, o = [], 0
for ln in lines:
    offs.append(o)
    o += len(ln) + 1

PHASE_RE = re.compile(r"^# (Phase\b.*|Course map|Closing principle)\s*$")
CHAPTER_RE = re.compile(r"^# (\d+)\.\s+(.*)$")
KATA_RE = re.compile(r"^## (\d+)\.(\d+)\s+(.*)$")

# find headings (ignoring fenced code)
headings = []
in_fence = False
for idx, ln in enumerate(lines):
    if ln.startswith("```"):
        in_fence = not in_fence
        continue
    if in_fence:
        continue
    if (m := PHASE_RE.match(ln)):
        headings.append((idx, "phase", m))
    elif (m := CHAPTER_RE.match(ln)):
        headings.append((idx, "chapter", m))
    elif (m := KATA_RE.match(ln)):
        headings.append((idx, "kata", m))


def body_of(hi: int, i: int) -> str:
    start = offs[hi] + len(lines[hi]) + 1
    end = offs[headings[i + 1][0]] if i + 1 < len(headings) else len(text)
    return text[start:end] if start <= len(text) else ""


# build the ordered tree
first = headings[0][0]
intro_body = text[0:offs[first]]
phases = [{"kind": "intro", "id": "intro", "title": "Introduction",
           "overview_body": intro_body, "chapters": []}]
cur_phase = phases[0]
cur_chapter = None

for i, (hi, kind, m) in enumerate(headings):
    body = body_of(hi, i)
    if kind == "phase":
        cur_phase = {"kind": "phase", "id": slugify(m.group(1)), "title": m.group(1).strip(),
                     "overview_body": body, "chapters": []}
        phases.append(cur_phase)
        cur_chapter = None
    elif kind == "chapter":
        cur_chapter = {"number": m.group(1), "title": m.group(2).strip(),
                       "id": "ch-" + m.group(1), "intro_body": body, "katas": []}
        cur_phase["chapters"].append(cur_chapter)
    else:  # kata
        num = f"{m.group(1)}.{m.group(2)}"
        cur_phase["chapters"] if cur_chapter else None
        cur_chapter["katas"].append({"number": num, "id": num.replace(".", "-"),
                                     "title": m.group(3).strip(), "body": body})

# write files
if os.path.exists(OUT):
    import shutil
    shutil.rmtree(OUT)

n_files = 0
for pp, phase in enumerate(phases):
    pdir = os.path.join(OUT, f"{pp:02d}-{slugify(phase['title'])}")
    os.makedirs(pdir, exist_ok=True)

    ov = {"kind": phase["kind"], "id": phase["id"], "title": phase["title"]}
    with open(os.path.join(pdir, "00-overview.md"), "w", encoding="utf-8") as f:
        f.write(dump_frontmatter(ov) + phase["overview_body"])
    n_files += 1

    for ch in phase["chapters"]:
        cc = int(ch["number"])
        meta = {"kind": "chapter", "id": ch["id"], "number": ch["number"],
                "title": ch["title"], "phase_id": phase["id"], "phase_title": phase["title"]}
        fn = f"{cc:02d}-00-{slugify(ch['title'])}.md"
        with open(os.path.join(pdir, fn), "w", encoding="utf-8") as f:
            f.write(dump_frontmatter(meta) + ch["intro_body"])
        n_files += 1

        for kata in ch["katas"]:
            ss = int(kata["number"].split(".")[1])
            meta = {"kind": "kata", "id": kata["id"], "number": kata["number"],
                    "title": kata["title"], "phase_id": phase["id"],
                    "phase_title": phase["title"], "chapter": ch["number"],
                    "chapter_title": ch["title"]}
            fn = f"{cc:02d}-{ss:02d}-{slugify(kata['title'])}.md"
            with open(os.path.join(pdir, fn), "w", encoding="utf-8") as f:
                f.write(dump_frontmatter(meta) + kata["body"])
            n_files += 1

print(f"Wrote {n_files} files into {OUT}/ across {len(phases)} phases")
