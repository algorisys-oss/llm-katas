---
kind: "kata"
id: "21-5"
number: "21.5"
title: "The feed-forward network"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

A per-position MLP that expands to 4× width and back (18.4). Attention mixes
information *across* positions; this transforms each position *independently*.

```python
class FeedForward(nn.Module):
    def __init__(self, config: Config):
        super().__init__()
        hidden = 4 * config.d_model
        self.network = nn.Sequential(
            nn.Linear(config.d_model, hidden),
            nn.GELU(),
            nn.Linear(hidden, config.d_model),
            nn.Dropout(config.dropout),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.network(x)
```

The same weights apply at every position — the FFN never looks sideways.
