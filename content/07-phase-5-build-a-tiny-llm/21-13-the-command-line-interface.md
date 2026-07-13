---
kind: "kata"
id: "21-13"
number: "21.13"
title: "The command-line interface"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

Finally, a `generate` entry point plus an argparse CLI so the module runs as
`python src/transformer/tinyllm.py train …` or `… generate …` (the exact commands
are in 22.2–22.3).

```python
def generate(
    checkpoint_path: Path,
    prompt: str,
    max_new_tokens: int,
    temperature: float,
    top_k: int | None,
    top_p: float | None,
) -> None:
    device = choose_device()
    model, tokenizer, _ = load_checkpoint(checkpoint_path, device)

    encoded_prompt = tokenizer.encode(prompt)
    token_ids = torch.tensor(
        [encoded_prompt],
        dtype=torch.long,
        device=device,
    )

    generated = model.generate(
        token_ids,
        max_new_tokens=max_new_tokens,
        temperature=temperature,
        top_k=top_k,
        top_p=top_p,
    )

    print(tokenizer.decode(generated[0].tolist()))


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)

    train_parser = subparsers.add_parser("train")
    train_parser.add_argument("--text", type=Path, required=True)
    train_parser.add_argument(
        "--checkpoint",
        type=Path,
        default=Path("models/tinyllm.pt"),
    )
    train_parser.add_argument("--steps", type=int, default=2000)

    generate_parser = subparsers.add_parser("generate")
    generate_parser.add_argument(
        "--checkpoint",
        type=Path,
        default=Path("models/tinyllm.pt"),
    )
    generate_parser.add_argument("--prompt", required=True)
    generate_parser.add_argument("--tokens", type=int, default=300)
    generate_parser.add_argument("--temperature", type=float, default=0.8)
    generate_parser.add_argument("--top-k", type=int, default=20)
    generate_parser.add_argument("--top-p", type=float, default=0.95)

    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    if args.command == "train":
        config = Config(max_steps=args.steps)
        train(args.text, args.checkpoint, config)
    elif args.command == "generate":
        generate(
            args.checkpoint,
            args.prompt,
            args.tokens,
            args.temperature,
            args.top_k,
            args.top_p,
        )
    else:
        raise AssertionError(f"unexpected command: {args.command}")


if __name__ == "__main__":
    main()
```

The `generate` **function** (a CLI command) is distinct from the `TinyLLM.generate`
**method** (the sampling loop) it calls — same name, different jobs.
