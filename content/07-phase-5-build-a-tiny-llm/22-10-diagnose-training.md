---
kind: "kata"
id: "22-10"
number: "22.10"
title: "Diagnose training"
phase_id: "phase-5-build-a-tiny-llm"
phase_title: "Phase 5 — Build a Tiny LLM"
chapter: "22"
chapter_title: "Train and understand TinyLLM"
---

### Training and validation loss both high

Possible causes:

- Too few steps
- Model too small
- Learning rate unsuitable
- Data too random or inconsistent
- Tokenization difficult

### Training loss falls, validation rises

Likely overfitting.

Try:

- More varied data
- Smaller model
- More dropout
- Earlier stopping
- Better train/validation split

### Loss becomes NaN

Check:

- Learning rate
- Invalid data
- Precision issues
- Exploding gradients
- Masking bugs

### Output repeats

Check:

- Training-data repetition
- Too-low temperature
- Overfitting
- Small/poor corpus
- Sampling configuration

---

