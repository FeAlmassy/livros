import numpy as np
from scipy import stats

# tentativas até o primeiro sucesso, com p = 0,2 (scipy conta a partir de 1)
G = stats.geom(p=0.2)
print(f"P(X = 1) = {G.pmf(1):.3f}, P(X = 5) = {G.pmf(5):.4f}")
print(f"P(X > 10) = {G.sf(10):.4f}   (fórmula: 0.8**10 = {0.8**10:.4f})")
print(f"média {G.mean():.1f}, variância {G.var():.1f}")

rng = np.random.default_rng(seed=11)
print(f"simulado: média {G.rvs(size=100_000, random_state=rng).mean():.3f}")
