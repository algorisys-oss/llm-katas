---
kind: "kata"
id: "21-8"
number: "21.8"
title: "The forward pass"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

The forward pass ties the components together: embed tokens, add positions, run
the blocks, normalize, and project to logits. When targets are supplied it also
returns the cross-entropy loss (22.5). This method lives **inside** `TinyLLM`.

```python
    def forward(
        self,
        token_ids: torch.Tensor,
        targets: torch.Tensor | None = None,
    ) -> tuple[torch.Tensor, torch.Tensor | None]:
        batch, sequence = token_ids.shape

        if sequence > self.config.block_size:
            raise ValueError(
                f"sequence length {sequence} exceeds "
                f"block_size {self.config.block_size}"
            )

        positions = torch.arange(sequence, device=token_ids.device)
        x = (
            self.token_embedding(token_ids)
            + self.position_embedding(positions)
        )
        x = self.dropout(x)
        x = self.blocks(x)
        x = self.final_norm(x)
        logits = self.lm_head(x)

        loss = None
        if targets is not None:
            loss = F.cross_entropy(
                logits.reshape(batch * sequence, self.vocabulary_size),
                targets.reshape(batch * sequence),
            )

        return logits, loss
```

`cross_entropy` needs 2-D logits and 1-D targets, so we flatten `(B, T, V)` to
`(B·T, V)` and `(B, T)` to `(B·T)` — every position becomes one classification
example.
