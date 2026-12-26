import numpy as np
from scipy import stats

rng = np.random.default_rng(seed=20)
u = rng.random(100_000)                  # uniformes em [0, 1)
taxa = 3.0
t = -np.log(1 - u) / taxa                # inversa da FDA da exponencial
print(f"média {t.mean():.4f} (teórica {1 / taxa:.4f})")
print(f"P(T > 0,5) ~ {np.mean(t > 0.5):.4f} (teórica {np.exp(-1.5):.4f})")

# o mesmo truque com qualquer FDA invertível: aqui, a normal
z = stats.norm.ppf(u)
print(f"normal pela inversa: média {z.mean():.4f}, dp {z.std():.4f}")
