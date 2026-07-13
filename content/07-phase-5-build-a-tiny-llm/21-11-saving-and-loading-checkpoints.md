---
kind: "kata"
id: "21-11"
number: "21.11"
title: "Saving and loading checkpoints"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

Persist the model weights, the tokenizer vocabulary, and the config together, so
generation can rebuild the exact same model later.

```python
def save_checkpoint(
    path: Path,
    model: TinyLLM,
    tokenizer: CharacterTokenizer,
    config: Config,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    torch.save(
        {
            "model_state": model.state_dict(),
            "tokenizer": tokenizer.state_dict(),
            "config": asdict(config),
        },
        path,
    )


def load_checkpoint(
    path: Path,
    device: torch.device,
) -> tuple[TinyLLM, CharacterTokenizer, Config]:
    checkpoint = torch.load(path, map_location=device, weights_only=False)
    config = Config(**checkpoint["config"])
    tokenizer = CharacterTokenizer.from_state_dict(checkpoint["tokenizer"])
    model = TinyLLM(tokenizer.vocabulary_size, config).to(device)
    model.load_state_dict(checkpoint["model_state"])
    model.eval()
    return model, tokenizer, config
```

`weights_only=False` is needed because the checkpoint stores the config dict — so
apply the same security caution as 10.11: only load checkpoints you produced or
trust.
