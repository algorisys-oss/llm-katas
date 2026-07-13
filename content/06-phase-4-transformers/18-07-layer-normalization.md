---
kind: "kata"
id: "18-7"
number: "18.7"
title: "Layer normalization"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "18"
chapter_title: "Multi-head attention, residuals, normalization, and FFN"
---

Layer normalization normalizes values across a token's feature dimension.

```python
layer_norm = nn.LayerNorm(d_model)
```

A common pre-normalized decoder block:

```python
class TransformerBlock(nn.Module):
    def __init__(self, d_model: int, num_heads: int, dropout: float = 0.0):
        super().__init__()
        self.norm1 = nn.LayerNorm(d_model)
        self.attention = CausalSelfAttention(d_model, num_heads, dropout)
        self.norm2 = nn.LayerNorm(d_model)
        self.ffn = FeedForward(d_model, dropout=dropout)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = x + self.attention(self.norm1(x))
        x = x + self.ffn(self.norm2(x))
        return x
```

Read the two lines slowly:

1. Normalize, attend, add residual.
2. Normalize, feed forward, add residual.

---

