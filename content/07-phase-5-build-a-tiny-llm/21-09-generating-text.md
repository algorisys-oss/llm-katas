---
kind: "kata"
id: "21-9"
number: "21.9"
title: "Generating text"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "21"
chapter_title: "Build the TinyLLM step by step"
---

The final `TinyLLM` method samples one token at a time using the controls from
chapter 19 — temperature, top-k, and top-p. Each step crops the context to
`block_size` (22.7), predicts, filters, samples, and appends.

```python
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
```

`@torch.no_grad()` disables gradient tracking (inference only), and only the last
position's logits matter for the next token. That completes the `TinyLLM` class.
