---
kind: "kata"
id: "21-4"
number: "21.4"
title: "Causal self-attention"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

This is chapters 17–18 as one module: project to Q/K/V, split into heads, score,
mask the future, softmax, combine values, then merge the heads back. The
upper-triangular mask is what makes it *causal* — position *t* can attend only to
positions ≤ *t* (17.5).

```python
class CausalSelfAttention(nn.Module):
    def __init__(self, config: Config):
        super().__init__()
        if config.d_model % config.num_heads != 0:
            raise ValueError("d_model must be divisible by num_heads")

        self.num_heads = config.num_heads
        self.head_dim = config.d_model // config.num_heads
        self.qkv = nn.Linear(config.d_model, 3 * config.d_model)
        self.output = nn.Linear(config.d_model, config.d_model)
        self.attention_dropout = nn.Dropout(config.dropout)
        self.output_dropout = nn.Dropout(config.dropout)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        batch, sequence, channels = x.shape

        q, k, v = self.qkv(x).chunk(3, dim=-1)

        q = q.view(
            batch, sequence, self.num_heads, self.head_dim
        ).transpose(1, 2)
        k = k.view(
            batch, sequence, self.num_heads, self.head_dim
        ).transpose(1, 2)
        v = v.view(
            batch, sequence, self.num_heads, self.head_dim
        ).transpose(1, 2)

        scores = q @ k.transpose(-2, -1) / math.sqrt(self.head_dim)

        causal_mask = torch.triu(
            torch.ones(
                sequence,
                sequence,
                device=x.device,
                dtype=torch.bool,
            ),
            diagonal=1,
        )
        scores = scores.masked_fill(causal_mask, float("-inf"))

        weights = torch.softmax(scores, dim=-1)
        weights = self.attention_dropout(weights)
        attended = weights @ v

        attended = (
            attended
            .transpose(1, 2)
            .contiguous()
            .view(batch, sequence, channels)
        )

        return self.output_dropout(self.output(attended))
```

One `nn.Linear` produces Q, K, and V together (`3 * d_model`), then `chunk`
splits them. Dividing scores by `sqrt(head_dim)` is the scaling from 17.3, and
`.contiguous()` before `.view` is the stride fix from 18.3.
