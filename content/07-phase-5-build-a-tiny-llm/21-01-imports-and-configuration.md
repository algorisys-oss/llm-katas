---
kind: "kata"
id: "21-1"
number: "21.1"
title: "Imports and configuration"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

Start the file with its imports and a single frozen `Config`. Freezing makes the
hyperparameters immutable for a run, and `asdict` (used in 21.11) lets us store
them inside the checkpoint so generation can rebuild the exact model.

```python
from __future__ import annotations

import argparse
import math
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import torch
import torch.nn.functional as F
from torch import nn


@dataclass(frozen=True)
class Config:
    batch_size: int = 32
    block_size: int = 64
    d_model: int = 128
    num_heads: int = 4
    num_layers: int = 4
    dropout: float = 0.1
    learning_rate: float = 3e-4
    max_steps: int = 2000
    eval_interval: int = 200
    eval_batches: int = 20
    seed: int = 42
```

`block_size` is the context length, `d_model` the model width, and
`num_layers` × `num_heads` the depth and head count from 18.2.
