---
kind: "kata"
id: "21-7"
number: "21.7"
title: "Assembling the model"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

`TinyLLM` holds a token embedding (15.3) and a learned position embedding (16.2),
a stack of `num_layers` blocks, a final normalization, and the vocabulary
projection. We build `__init__` and the weight initializer here; the `forward` and
`generate` methods come next.

```python
class TinyLLM(nn.Module):
    def __init__(self, vocabulary_size: int, config: Config):
        super().__init__()
        self.config = config
        self.vocabulary_size = vocabulary_size

        self.token_embedding = nn.Embedding(
            vocabulary_size,
            config.d_model,
        )
        self.position_embedding = nn.Embedding(
            config.block_size,
            config.d_model,
        )
        self.dropout = nn.Dropout(config.dropout)
        self.blocks = nn.Sequential(*[
            TransformerBlock(config)
            for _ in range(config.num_layers)
        ])
        self.final_norm = nn.LayerNorm(config.d_model)
        self.lm_head = nn.Linear(
            config.d_model,
            vocabulary_size,
            bias=False,
        )

        self.apply(self._initialize_weights)

        # Weight tying: the token input table and output classifier share one
        # tensor. Tie *after* initialization so the shared weight is initialized
        # exactly once (as an Embedding); tying earlier would let `apply` also
        # re-initialize it through the Linear branch.
        self.lm_head.weight = self.token_embedding.weight

    @staticmethod
    def _initialize_weights(module: nn.Module) -> None:
        if isinstance(module, nn.Linear):
            nn.init.normal_(module.weight, mean=0.0, std=0.02)
            if module.bias is not None:
                nn.init.zeros_(module.bias)
        elif isinstance(module, nn.Embedding):
            nn.init.normal_(module.weight, mean=0.0, std=0.02)
```

Weight tying means the input embedding matrix and the output classifier are the
same parameters — fewer weights and a common vocabulary representation. The
methods below (`forward`, `generate`) belong to this same class, so keep them
indented inside `TinyLLM`.
