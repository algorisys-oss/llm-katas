---
kind: "kata"
id: "5-7"
number: "5.7"
title: "Standardization"
phase_id: "phase-1-numerical-and-tabular-data"
phase_title: "Phase 1 — Numerical and tabular data"
chapter: "5"
chapter_title: "NumPy for processing"
---

Many models behave better when numerical features have comparable scales.

```python
x = np.array([100.0, 120.0, 140.0, 160.0])
mean = x.mean()
std = x.std()
z = (x - mean) / std

print("mean:", z.mean())
print("std:", z.std())
print(z)
```

Formula:

\[
z_i = \frac{x_i - \mu}{\sigma}
\]

**Question:** Does standardization make data “normal” or Gaussian?

No. It changes location and scale; it does not guarantee a normal distribution.

**Watch the degrees of freedom.** `numpy`'s `std` defaults to the population
standard deviation (`ddof=0`), while pandas `Series.std()` / `DataFrame.std()`
default to the sample standard deviation (`ddof=1`). scikit-learn's
`StandardScaler` uses `ddof=0`. If you standardize with NumPy in one place and
pandas in another, the numbers will differ slightly for the same data. Set `ddof`
explicitly when it matters.

---

