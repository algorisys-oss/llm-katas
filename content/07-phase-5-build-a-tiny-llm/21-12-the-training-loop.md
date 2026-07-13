---
kind: "kata"
id: "21-12"
number: "21.12"
title: "The training loop"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

The `train` function wires everything together: seed for reproducibility, build the
tokenizer, dataset, model, and optimizer, then loop — periodically evaluate, draw a
batch, forward, backward, clip gradients, and step. Chapter 22.4 reads these lines
back one Socratic question at a time.

```python
def train(
    text_path: Path,
    checkpoint_path: Path,
    config: Config,
) -> None:
    torch.manual_seed(config.seed)
    device = choose_device()

    text = text_path.read_text(encoding="utf-8")
    tokenizer = CharacterTokenizer(text)
    dataset = TextDataset(text, tokenizer)
    model = TinyLLM(tokenizer.vocabulary_size, config).to(device)
    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=config.learning_rate,
    )

    parameter_count = sum(parameter.numel() for parameter in model.parameters())
    print(f"device: {device}")
    print(f"vocabulary: {tokenizer.vocabulary_size}")
    print(f"parameters: {parameter_count:,}")

    model.train()
    for step in range(config.max_steps + 1):
        if step % config.eval_interval == 0:
            losses = estimate_loss(model, dataset, config, device)
            print(
                f"step={step:5d} "
                f"train={losses['train']:.4f} "
                f"validation={losses['validation']:.4f}"
            )

        x, y = dataset.batch(
            "train",
            config.batch_size,
            config.block_size,
            device,
        )
        _, loss = model(x, y)
        assert loss is not None

        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
        optimizer.step()

    save_checkpoint(checkpoint_path, model, tokenizer, config)
    print(f"saved: {checkpoint_path}")
```

The four lines `zero_grad → backward → clip → step` are the heart of training;
gradient clipping (22.4) keeps the occasional large update from destabilizing the
run.
