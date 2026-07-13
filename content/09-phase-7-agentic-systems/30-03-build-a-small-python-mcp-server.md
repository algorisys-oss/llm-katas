---
kind: "kata"
id: "30-3"
number: "30.3"
title: "Build a small Python MCP server"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "30"
chapter_title: "MCP: connecting AI applications to tools and context"
---

The official Python SDK evolves, so verify the current SDK documentation. A common FastMCP-style server looks like this:

```python
from __future__ import annotations

from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ml-ai-study-tools")
NOTES_DIRECTORY = Path("notes").resolve()
NOTES_DIRECTORY.mkdir(exist_ok=True)


@mcp.tool()
def calculate_mean(values: list[float]) -> float:
    """Return the arithmetic mean of a non-empty list."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


@mcp.tool()
def save_study_note(filename: str, content: str) -> str:
    """Save a Markdown study note inside the controlled notes directory."""
    if not filename.endswith(".md"):
        raise ValueError("filename must end with .md")

    candidate = (NOTES_DIRECTORY / filename).resolve()
    if candidate.parent != NOTES_DIRECTORY:
        raise ValueError("path traversal is not allowed")

    candidate.write_text(content, encoding="utf-8")
    return f"saved {candidate.name}"


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Install the SDK according to the current official guide. Save as `src/agents/study_mcp_server.py` and configure an MCP-capable host with the absolute path to the script/interpreter.

---

