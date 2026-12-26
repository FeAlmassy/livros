import numpy as np

rng = np.random.default_rng(seed=23)
n, sigma2 = 5, 4.0
amostras = rng.normal(10, np.sqrt(sigma2), size=(200_000, n))
v_n = amostras.var(axis=1, ddof=0)         # divide por n
v_n1 = amostras.var(axis=1, ddof=1)        # divide por n - 1
print(f"verdadeira: {sigma2}")
print(f"divisor n:     média {v_n.mean():.3f}  (teoria {sigma2 * (n - 1) / n:.3f})")
print(f"divisor n - 1: média {v_n1.mean():.3f}")
for nome, v in [("n", v_n), ("n - 1", v_n1)]:
    print(f"EQM com divisor {nome}: {np.mean((v - sigma2) ** 2):.3f}")
