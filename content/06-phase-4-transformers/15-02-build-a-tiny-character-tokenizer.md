---
kind: "kata"
id: "15-2"
number: "15.2"
title: "Build a tiny character tokenizer"
phase_id: "phase-4-transformers"
phase_title: "Phase 4 — Transformers"
chapter: "15"
chapter_title: "From text to tokens and embeddings"
---

Character tokenization is inefficient for real LLMs but excellent for learning.

```python
text = "hello transformer"
characters = sorted(set(text))

stoi = {character: index for index, character in enumerate(characters)}
itos = {index: character for character, index in stoi.items()}


def encode(value: str) -> list[int]:
    return [stoi[character] for character in value]


def decode(token_ids: list[int]) -> str:
    return "".join(itos[token_id] for token_id in token_ids)


encoded = encode("hello")
print(encoded)
print(decode(encoded))
```

### Socratic question

Does token ID `10` mean “more” than token ID `2`?

No. Token IDs are categorical identifiers, not meaningful numeric magnitudes.

That is why we need embeddings.

---

