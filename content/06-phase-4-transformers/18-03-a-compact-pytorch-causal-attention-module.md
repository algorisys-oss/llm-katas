---
kind: "kata"
id: "18-3"
number: "18.3"
title: "A compact PyTorch causal attention module"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "18"
chapter_title: "Multi-head attention, residuals, normalization, and FFN"
---

```python
from __future__ import annotations

import math
import torch
from torch import nn


class CausalSelfAttention(nn.Module):
    def __init__(self, d_model: int, num_heads: int, dropout: float = 0.0):
        super().__init__()
        if d_model % num_heads != 0:
            raise ValueError("d_model must be divisible by num_heads")

        self.d_model = d_model
        self.num_heads = num_heads
        self.head_dim = d_model // num_heads

        self.qkv = nn.Linear(d_model, 3 * d_model)
        self.output = nn.Linear(d_model, d_model)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        batch, sequence, channels = x.shape

        qkv = self.qkv(x)
        q, k, v = qkv.chunk(3, dim=-1)

        def split_heads(value: torch.Tensor) -> torch.Tensor:
            return (
                value
                .view(batch, sequence, self.num_heads, self.head_dim)
                .transpose(1, 2)
            )

        q = split_heads(q)
        k = split_heads(k)
        v = split_heads(v)

        scores = q @ k.transpose(-2, -1) / math.sqrt(self.head_dim)

        causal_mask = torch.triu(
            torch.ones(sequence, sequence, device=x.device, dtype=torch.bool),
            diagonal=1,
        )
        scores = scores.masked_fill(causal_mask, float("-inf"))

        weights = torch.softmax(scores, dim=-1)
        weights = self.dropout(weights)
        attended = weights @ v

        merged = (
            attended
            .transpose(1, 2)
            .contiguous()
            .view(batch, sequence, channels)
        )

        return self.output(merged)
```

### Shape checkpoint

Why call `.contiguous()` before `.view()`?

Transpose changes the logical stride layout. `.contiguous()` materializes a layout that `.view()` can safely reinterpret.

---

