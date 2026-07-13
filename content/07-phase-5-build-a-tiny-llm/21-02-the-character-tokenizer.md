---
kind: "kata"
id: "21-2"
number: "21.2"
title: "The character tokenizer"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

The same idea as 15.2 — map each distinct character to an integer id and back —
now with `state_dict` / `from_state_dict` so a trained model can save and rebuild
its exact vocabulary.

```python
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
```

The vocabulary is fixed at training time; `encode` rejects any character the
model never saw.
