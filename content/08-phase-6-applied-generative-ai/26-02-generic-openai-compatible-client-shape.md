---
kind: "kata"
id: "26-2"
number: "26.2"
title: "Generic OpenAI-compatible client shape"
phase_id: "phase-6-applied-generative-ai"
phase_title: "Phase 6 — Applied generative AI"
chapter: "26"
chapter_title: "Run a local model with LM Studio"
---

Many local servers support an OpenAI-compatible endpoint. The following uses plain HTTP so the request structure is visible:

```python
from __future__ import annotations

import json
import urllib.request


def local_chat(
    model: str,
    messages: list[dict[str, str]],
    base_url: str = "http://localhost:1234/v1",
) -> str:
    payload = json.dumps({
        "model": model,
        "messages": messages,
        "temperature": 0.2,
    }).encode("utf-8")

    request = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    with urllib.request.urlopen(request, timeout=120) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["choices"][0]["message"]["content"]
```

Check the server's current compatibility documentation before assuming every parameter is supported.

---

