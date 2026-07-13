---
kind: "kata"
id: "23-3"
number: "23.3"
title: "Tiny routing demonstration"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "23"
chapter_title: "Dense versus Mixture-of-Experts models"
---

```python
from __future__ import annotations

import torch
from torch import nn


class Expert(nn.Module):
    def __init__(self, d_model: int, hidden: int):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(d_model, hidden),
            nn.ReLU(),
            nn.Linear(hidden, d_model),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.network(x)


class SimpleTop1MoE(nn.Module):
    def __init__(self, d_model: int, hidden: int, num_experts: int):
        super().__init__()
        self.router = nn.Linear(d_model, num_experts)
        self.experts = nn.ModuleList([
            Expert(d_model, hidden) for _ in range(num_experts)
        ])

    def forward(
        self,
        x: torch.Tensor,
    ) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        # x: (batch, sequence, d_model)
        router_logits = self.router(x)
        router_probabilities = torch.softmax(router_logits, dim=-1)
        selected = router_probabilities.argmax(dim=-1)

        output = torch.zeros_like(x)
        flat_x = x.reshape(-1, x.shape[-1])
        flat_output = output.reshape(-1, output.shape[-1])
        flat_selected = selected.reshape(-1)
        flat_probabilities = router_probabilities.reshape(
            -1, router_probabilities.shape[-1]
        )

        for expert_index, expert in enumerate(self.experts):
            mask = flat_selected == expert_index
            if mask.any():
                expert_output = expert(flat_x[mask])
                gate = flat_probabilities[mask, expert_index].unsqueeze(-1)
                flat_output[mask] = gate * expert_output

        return output, router_probabilities, selected


x = torch.randn(2, 5, 16)
moe = SimpleTop1MoE(d_model=16, hidden=64, num_experts=4)
output, probabilities, selected = moe(x)

print(output.shape)
print(selected)
```

This is educational, not an efficient distributed MoE implementation.

Note the gate here is the selected expert's **raw** softmax probability. That is
fine for top-1 routing, where each token uses exactly one expert. Top-2 (or top-k)
routing normally **renormalizes** the chosen experts' gate values so they sum to 1
before combining their outputs; otherwise the block's output magnitude would
depend on how confident the router happened to be.

---

