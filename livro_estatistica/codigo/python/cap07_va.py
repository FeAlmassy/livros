from fractions import Fraction
from itertools import product
import numpy as np

# X = soma de dois dados: a função de probabilidade, exata
pmf = {}
for d1, d2 in product(range(1, 7), repeat=2):
    pmf[d1 + d2] = pmf.get(d1 + d2, 0) + Fraction(1, 36)

EX = sum(x * p for x, p in pmf.items())
VX = sum((x - EX) ** 2 * p for x, p in pmf.items())
print("36 p(x):", [int(36 * pmf[x]) for x in sorted(pmf)])
print(f"p(7) = {pmf[7]}")
print(f"E[X] = {EX}, Var(X) = {VX} = {float(VX):.4f}")

# a mesma coisa em ponto flutuante, com vetores do numpy
x = np.array(sorted(pmf)); p = np.array([float(pmf[k]) for k in x])
print(f"numpy: E = {x @ p:.4f}, Var = {((x - x @ p) ** 2) @ p:.4f}")
