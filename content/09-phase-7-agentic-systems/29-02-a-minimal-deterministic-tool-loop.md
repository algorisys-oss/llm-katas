---
kind: "kata"
id: "29-2"
number: "29.2"
title: "A minimal deterministic tool loop"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "29"
chapter_title: "What makes a system an agent?"
---

Before connecting an LLM, understand the mechanics with explicit routing.

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class ToolResult:
    ok: bool
    output: str


Tool = Callable[[str], ToolResult]


def calculator(expression: str) -> ToolResult:
    # Educational example: support only a deliberately tiny grammar.
    allowed = set("0123456789.+-*/() ")
    if not expression or any(character not in allowed for character in expression):
        return ToolResult(False, "unsupported expression")

    # eval remains dangerous in general. This narrow character filter is still
    # not a production mathematical parser.
    try:
        value = eval(expression, {"__builtins__": {}}, {})
    except Exception as error:
        return ToolResult(False, f"calculation failed: {error}")

    return ToolResult(True, str(value))


TOOLS: dict[str, Tool] = {
    "calculator": calculator,
}


def execute_tool(name: str, argument: str) -> ToolResult:
    tool = TOOLS.get(name)
    if tool is None:
        return ToolResult(False, f"unknown tool: {name}")
    return tool(argument)
```

Production guidance: use a real parser, strict schemas, timeouts, resource limits, and audit logs.

---

