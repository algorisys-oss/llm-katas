---
kind: "kata"
id: "25-2"
number: "25.2"
title: "Call the local API from Python"
phase_id: "phase-6-applied-generative-ai"
phase_title: "Phase 6 — Applied generative AI"
chapter: "25"
chapter_title: "Run a local model with Ollama"
---

```python
from __future__ import annotations

import json
import urllib.error
import urllib.request


def ollama_generate(
    model: str,
    prompt: str,
    base_url: str = "http://localhost:11434",
) -> str:
    payload = json.dumps({
        "model": model,
        "prompt": prompt,
        "stream": False,
    }).encode("utf-8")

    request = urllib.request.Request(
        f"{base_url}/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as error:
        raise RuntimeError(
            "Could not reach Ollama. Confirm that the service is running."
        ) from error

    return str(result["response"])


print(ollama_generate(
    model="<installed-model-name>",
    prompt="Explain overfitting using one concrete analogy.",
))
```

---

