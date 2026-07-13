"""TinyLLM — a from-scratch, character-level, decoder-only Transformer.

This is the complete reference implementation assembled from chapter 21 of the
tutorial (katas 21.1–21.13), provided so learners can diff their own build
against a known-good version. Every part is a Phase 4 concept expressed as code:
token/position embeddings (15–16), masked multi-head attention (17–18),
residuals and layer normalization (18), and temperature/top-k/top-p
sampling (19).

Run it as a script:

    python src/transformer/tinyllm.py train    --text data/corpus.txt
    python src/transformer/tinyllm.py generate  --prompt "Hello"

See chapter 22 for the training/generation walkthrough.
"""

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


class CharacterTokenizer:
    def __init__(self, text: str):
        characters = sorted(set(text))
        if len(characters) < 2:
            raise ValueError("training text must contain at least two characters")

        self.stoi = {
            character: index for index, character in enumerate(characters)
        }
        self.itos = {
            index: character for character, index in self.stoi.items()
        }

    @property
    def vocabulary_size(self) -> int:
        return len(self.stoi)

    def encode(self, text: str) -> list[int]:
        unknown = sorted(set(text) - set(self.stoi))
        if unknown:
            raise ValueError(f"unknown characters: {unknown}")
        return [self.stoi[character] for character in text]

    def decode(self, token_ids: list[int]) -> str:
        try:
            return "".join(self.itos[token_id] for token_id in token_ids)
        except KeyError as error:
            raise ValueError(f"unknown token ID: {error.args[0]}") from error

    def state_dict(self) -> dict[str, Any]:
        return {"stoi": self.stoi}

    @classmethod
    def from_state_dict(cls, state: dict[str, Any]) -> "CharacterTokenizer":
        instance = cls.__new__(cls)
        instance.stoi = {str(k): int(v) for k, v in state["stoi"].items()}
        instance.itos = {v: k for k, v in instance.stoi.items()}
        return instance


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


class FeedForward(nn.Module):
    def __init__(self, config: Config):
        super().__init__()
        hidden = 4 * config.d_model
        self.network = nn.Sequential(
            nn.Linear(config.d_model, hidden),
            nn.GELU(),
            nn.Linear(hidden, config.d_model),
            nn.Dropout(config.dropout),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.network(x)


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

    @torch.no_grad()
    def generate(
        self,
        token_ids: torch.Tensor,
        max_new_tokens: int,
        *,
        temperature: float = 1.0,
        top_k: int | None = None,
        top_p: float | None = None,
    ) -> torch.Tensor:
        if temperature <= 0:
            raise ValueError("temperature must be positive")
        if top_k is not None and top_k <= 0:
            raise ValueError("top_k must be positive")
        if top_p is not None and not 0 < top_p <= 1:
            raise ValueError("top_p must be in (0, 1]")

        self.eval()

        for _ in range(max_new_tokens):
            context = token_ids[:, -self.config.block_size :]
            logits, _ = self(context)
            next_logits = logits[:, -1, :] / temperature

            if top_k is not None:
                k = min(top_k, next_logits.shape[-1])
                threshold = torch.topk(next_logits, k).values[:, -1:]
                next_logits = next_logits.masked_fill(
                    next_logits < threshold,
                    float("-inf"),
                )

            if top_p is not None:
                sorted_logits, sorted_indices = torch.sort(
                    next_logits,
                    descending=True,
                    dim=-1,
                )
                sorted_probabilities = torch.softmax(sorted_logits, dim=-1)
                cumulative = torch.cumsum(sorted_probabilities, dim=-1)

                remove = cumulative > top_p
                remove[..., 1:] = remove[..., :-1].clone()
                remove[..., 0] = False
                sorted_logits = sorted_logits.masked_fill(
                    remove,
                    float("-inf"),
                )

                next_logits = torch.full_like(
                    next_logits,
                    float("-inf"),
                )
                next_logits.scatter_(
                    dim=-1,
                    index=sorted_indices,
                    src=sorted_logits,
                )

            probabilities = torch.softmax(next_logits, dim=-1)
            next_token = torch.multinomial(probabilities, num_samples=1)
            token_ids = torch.cat((token_ids, next_token), dim=1)

        return token_ids


def choose_device() -> torch.device:
    if torch.cuda.is_available():
        return torch.device("cuda")
    if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


@torch.no_grad()
def estimate_loss(
    model: TinyLLM,
    dataset: TextDataset,
    config: Config,
    device: torch.device,
) -> dict[str, float]:
    model.eval()
    result: dict[str, float] = {}

    for split in ("train", "validation"):
        losses = []
        for _ in range(config.eval_batches):
            x, y = dataset.batch(
                split,
                config.batch_size,
                config.block_size,
                device,
            )
            _, loss = model(x, y)
            assert loss is not None
            losses.append(loss.item())
        result[split] = sum(losses) / len(losses)

    model.train()
    return result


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
