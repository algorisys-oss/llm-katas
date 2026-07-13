---
kind: "kata"
id: "30-4"
number: "30.4"
title: "Why stdout matters for stdio transport"
phase_id: "phase-7-agentic-systems"
phase_title: "Phase 7 — Agentic systems"
chapter: "30"
chapter_title: "MCP: connecting AI applications to tools and context"
---

With stdio transport, protocol messages use standard input/output. Unstructured `print()` calls to stdout can corrupt the protocol stream.

Use logging to stderr:

```python
import logging
import sys

logging.basicConfig(stream=sys.stderr, level=logging.INFO)
```

---

