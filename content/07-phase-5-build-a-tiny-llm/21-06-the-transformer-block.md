---
kind: "kata"
id: "21-6"
number: "21.6"
title: "The Transformer block"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

Combine attention and the feed-forward network into one pre-normalized block
(18.7): normalize → attend → add residual, then normalize → feed forward → add
residual.

```python
class TransformerBlock(nn.Module):
    def __init__(self, config: Config):
        super().__init__()
        self.norm1 = nn.LayerNorm(config.d_model)
        self.attention = CausalSelfAttention(config)
        self.norm2 = nn.LayerNorm(config.d_model)
        self.feed_forward = FeedForward(config)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = x + self.attention(self.norm1(x))
        x = x + self.feed_forward(self.norm2(x))
        return x
```

**Question:** Why `x = x + self.attention(...)` instead of
`x = self.attention(...)`?

<details>
<summary>Answer</summary>

The `x +` is the residual connection (18.6). Each sub-layer *adds* a correction
to `x` rather than replacing it, which keeps a direct gradient path through deep
stacks and makes them trainable.

</details>
