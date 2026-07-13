---
kind: "kata"
id: "18-4"
number: "18.4"
title: "Feed-forward network"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "18"
chapter_title: "Multi-head attention, residuals, normalization, and FFN"
---

After attention mixes information across positions, an FFN transforms each position independently.

Typical structure:

\[
FFN(x) = W_2\phi(W_1x + b_1) + b_2
\]

```python
class FeedForward(nn.Module):
    def __init__(
        self,
        d_model: int,
        expansion: int = 4,
        dropout: float = 0.0,
    ):
        super().__init__()
        hidden = expansion * d_model
        self.network = nn.Sequential(
            nn.Linear(d_model, hidden),
            nn.GELU(),
            nn.Linear(hidden, d_model),
            nn.Dropout(dropout),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.network(x)
```

**Question:** Does the FFN mix token positions?

No. The same FFN is applied to each position independently. Attention performs cross-position communication.

---

