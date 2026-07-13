#!/usr/bin/env python3
"""Assemble the per-kata content tree back into a single Markdown file (for PDF).

    python3 scripts/assemble.py content build/tutorial.md
"""
from __future__ import annotations

import os
import sys

from katalib import assemble_markdown, build_tree

CONTENT = sys.argv[1] if len(sys.argv) > 1 else "content"
OUT = sys.argv[2] if len(sys.argv) > 2 else "build/tutorial.md"

md = assemble_markdown(build_tree(CONTENT))
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
open(OUT, "w", encoding="utf-8").write(md)
print(f"Wrote {OUT} ({len(md):,} bytes)")
