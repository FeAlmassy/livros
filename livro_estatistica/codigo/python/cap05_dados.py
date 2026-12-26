from fractions import Fraction
from itertools import product
import numpy as np

# enumeração exata: os 36 resultados de dois dados
omega = list(product(range(1, 7), repeat=2))
A = [r for r in omega if sum(r) == 7]
print(f"|Ω| = {len(omega)}, |A| = {len(A)}, "
      f"P(A) = {Fraction(len(A), len(omega))}")

# simulação: 100 000 lançamentos dos dois dados
rng = np.random.default_rng(seed=6)
d = rng.integers(1, 7, size=(100_000, 2))
print(f"simulado: {np.mean(d.sum(axis=1) == 7):.4f}"
      f"  (exato {1 / 6:.4f})")
