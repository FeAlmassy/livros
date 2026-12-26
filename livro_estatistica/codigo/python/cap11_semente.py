import numpy as np

a = np.random.default_rng(seed=42)
b = np.random.default_rng(seed=42)
c = np.random.default_rng(seed=43)
print("semente 42:", a.integers(1, 7, size=8))
print("semente 42:", b.integers(1, 7, size=8))
print("semente 43:", c.integers(1, 7, size=8))
