---
kind: "kata"
id: "22-12"
number: "22.12"
title: "Subword tokenization"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

The `CharacterTokenizer` (21.2) is the smallest possible vocabulary — one id per
character. That is easy to reason about, but it makes every sequence long and
forces the model to relearn common spellings from scratch. Real LLMs use
**subword** tokenization: they learn a vocabulary of frequent character chunks so
that `"the"` can become a single token while a rare word still decomposes into
pieces. Nothing is ever out-of-vocabulary because the characters remain as a
fallback.

Byte-Pair Encoding (BPE) learns that vocabulary by repeatedly merging the most
frequent adjacent pair of tokens. Here is the whole idea in a few lines — start
from characters, then merge:

```python
from collections import Counter

def adjacent_pairs(tokens):
    return Counter(zip(tokens, tokens[1:]))

def merge_pair(tokens, pair):
    merged, i = [], 0
    while i < len(tokens):
        if i < len(tokens) - 1 and (tokens[i], tokens[i + 1]) == pair:
            merged.append(tokens[i] + tokens[i + 1])   # glue the pair together
            i += 2
        else:
            merged.append(tokens[i])
            i += 1
    return merged

text = "reading a reader rereads the readable reader"
tokens = list(text)                      # start: one token per character
print(f"start: {len(tokens)} tokens, vocabulary {len(set(tokens))}")

for step in range(6):
    pairs = adjacent_pairs(tokens)
    (best, count), = pairs.most_common(1)
    if count < 2:                        # nothing worth merging any more
        break
    tokens = merge_pair(tokens, best)
    glued = best[0] + best[1]
    print(f"merge {step + 1}: {best[0]!r}+{best[1]!r} -> {glued!r:8}  {len(tokens)} tokens")

print("final tokens:", tokens)
```

Each merge grows the vocabulary by one entry and shortens the sequence. Watch the
merges assemble a word from the bottom up: `"re"` → `"rea"` → `"read"` → `" read"`
→ `" reader"`. Those are exactly the frequent chunks a character model wasted
capacity re-deriving one letter at a time.

**Question:** A shorter sequence for the same text — why does that directly help a
Transformer?

<details>
<summary>Answer</summary>

Attention cost grows with the square of the sequence length (22.11), and the
context window `block_size` holds a fixed number of *tokens*. Fewer tokens per
sentence means cheaper attention and more actual text inside the same context.

</details>

Production tokenizers (GPT's `tiktoken`, SentencePiece) are this same merge idea
run to tens of thousands of merges over a huge corpus, operating on raw bytes so
every possible input is representable. Swapping `CharacterTokenizer` for one of
those — keeping the rest of TinyLLM unchanged — is the single highest-leverage
step toward a modern model.

---
