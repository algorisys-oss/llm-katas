---
kind: "kata"
id: "21-3"
number: "21.3"
title: "Batching the data"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

Encode the text once, split it into train/validation, then draw random windows.
Each target `y` is the input `x` shifted forward by one position — the
self-supervised next-token objective from 7.4.

```python
class TextDataset:
    def __init__(
        self,
        text: str,
        tokenizer: CharacterTokenizer,
        train_fraction: float = 0.9,
    ):
        if not 0 < train_fraction < 1:
            raise ValueError("train_fraction must be between 0 and 1")

        encoded = torch.tensor(tokenizer.encode(text), dtype=torch.long)
        if len(encoded) < 10:
            raise ValueError("training text is too short")

        split_index = int(len(encoded) * train_fraction)
        self.train = encoded[:split_index]
        self.validation = encoded[split_index:]

    def batch(
        self,
        split: str,
        batch_size: int,
        block_size: int,
        device: torch.device,
    ) -> tuple[torch.Tensor, torch.Tensor]:
        data = self.train if split == "train" else self.validation

        if len(data) <= block_size:
            raise ValueError(
                f"{split} data has {len(data)} tokens; "
                f"it must exceed block_size={block_size}"
            )

        starts = torch.randint(
            low=0,
            high=len(data) - block_size,
            size=(batch_size,),
        )

        x = torch.stack([
            data[start : start + block_size]
            for start in starts.tolist()
        ])
        y = torch.stack([
            data[start + 1 : start + block_size + 1]
            for start in starts.tolist()
        ])

        return x.to(device), y.to(device)
```

**Question:** `x` and `y` have the same shape `(batch_size, block_size)`. Why is
`y` just `x` shifted by one?

<details>
<summary>Answer</summary>

At every position the model predicts the *next* token, so the correct answer for
position *t* is the token at *t+1*. Shifting the window by one gives that target
for all positions at once.

</details>
