import numpy as np
from scipy import stats

# 60 caras em 100: a moeda é honesta?
k, n = 60, 100
res = stats.binomtest(k, n, p=0.5)                 # bilateral por padrão
print(f"p-valor exato: {res.pvalue:.4f}")
z = (k - n * 0.5) / np.sqrt(n * 0.25)
print(f"z = {z:.2f}; p-valor pela normal: {2 * stats.norm.sf(abs(z)):.4f}")

rng = np.random.default_rng(seed=28)               # e por simulação
caras = rng.binomial(n, 0.5, size=200_000)
print(f"p-valor simulado: {np.mean(np.abs(caras - 50) >= 10):.4f}")
