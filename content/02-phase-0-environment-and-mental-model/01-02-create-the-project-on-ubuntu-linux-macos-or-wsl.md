---
kind: "kata"
id: "1-2"
number: "1.2"
title: "Create the project on Ubuntu, Linux, macOS, or WSL"
phase_id: "phase-0-environment-and-mental-model"
phase_title: "Phase 0 — Environment and mental model"
chapter: "1"
chapter_title: "Set up the learning environment"
---

```bash
mkdir -p ml-ai-python
cd ml-ai-python

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install numpy pandas scikit-learn matplotlib jupyterlab ipykernel torch
```

TensorFlow is optional for most of the course:

```bash
python -m pip install tensorflow
```

If TensorFlow is not available for your Python/platform combination, complete the tensor chapter in Google Colab or use the NumPy and PyTorch equivalents shown later.

### Windows PowerShell activation

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### Verify the environment

```bash
python - <<'PY'
import numpy
import pandas
import sklearn
import torch

print("NumPy:", numpy.__version__)
print("pandas:", pandas.__version__)
print("scikit-learn:", sklearn.__version__)
print("PyTorch:", torch.__version__)
PY
```

---

