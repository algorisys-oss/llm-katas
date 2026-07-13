---
kind: "kata"
id: "22-14"
number: "22.14"
title: "A minimal evaluation harness"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

Watching the loss scroll by (21.12) tells you training is progressing, but it
does not give you one comparable number per checkpoint. An **evaluation harness**
does: it turns a model into a small, repeatable score card so you can say
*"checkpoint B is better than checkpoint A"* with evidence instead of impressions.

The minimum useful harness combines two things you already built — held-out
perplexity (22.6, a quantitative score) and a fixed-prompt sample (a qualitative
sniff test) — behind one call:

```python
import math
import torch

@torch.no_grad()
def evaluate(model, tokenizer, dataset, config, device, *, prompt, sample_tokens=200):
    model.eval()

    losses = []                                   # held-out (validation) loss
    for _ in range(config.eval_batches):
        x, y = dataset.batch(
            "validation", config.batch_size, config.block_size, device
        )
        _, loss = model(x, y)
        losses.append(loss.item())
    validation_loss = sum(losses) / len(losses)

    ids = torch.tensor(
        [tokenizer.encode(prompt)], dtype=torch.long, device=device
    )
    generated = model.generate(
        ids, max_new_tokens=sample_tokens, temperature=0.8, top_k=20
    )
    sample = tokenizer.decode(generated[0].tolist())

    return {
        "validation_loss": validation_loss,
        "perplexity": math.exp(validation_loss),
        "sample": sample,
    }
```

Call it after training and print the card:

```text
report = evaluate(model, tokenizer, dataset, config, device, prompt="The ")
print(f"val loss   : {report['validation_loss']:.4f}")
print(f"perplexity : {report['perplexity']:.2f}")
print(f"sample     : {report['sample']!r}")
```

Because the validation batches and the sample prompt are held fixed, two
checkpoints become directly comparable. That is the whole discipline behind the
eval suites used on large models — held-out loss for a trend line, plus fixed
prompts a human still reads, so a lower loss that produces worse text cannot slip
by unnoticed.

**Question:** Why keep the qualitative sample if perplexity already dropped?

<details>
<summary>Answer</summary>

Perplexity measures average next-token surprise, not usefulness. A model can post
a slightly lower loss while producing repetitive or degenerate text (or the
tokenizer/eval set changed and the numbers are no longer comparable). The fixed
sample is the cheap guard that keeps the metric honest.

</details>

---
