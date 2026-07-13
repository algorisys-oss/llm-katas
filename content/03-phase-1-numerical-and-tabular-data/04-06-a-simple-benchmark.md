---
kind: "kata"
id: "4-6"
number: "4.6"
title: "A simple benchmark"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "4"
chapter_title: "Python list vs NumPy array vs tensor"
---

```python
import time
import numpy as np

n = 2_000_000
values = list(range(n))
array = np.arange(n, dtype=np.float64)

start = time.perf_counter()
list_result = [x * 2.0 + 1.0 for x in values]
list_time = time.perf_counter() - start

start = time.perf_counter()
array_result = array * 2.0 + 1.0
array_time = time.perf_counter() - start

print(f"list:  {list_time:.4f}s")
print(f"NumPy: {array_time:.4f}s")
print("same first values:", list_result[:3], array_result[:3])
```

Do not turn one benchmark into a universal law. Small arrays, allocation, memory bandwidth, and operation choice all affect results.

---

