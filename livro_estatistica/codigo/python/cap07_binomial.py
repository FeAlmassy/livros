import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import _estilo

X = stats.binom(n=10, p=0.3)          # 10 tentativas, sucesso com chance 0,3
print(f"P(X = 3)  = {X.pmf(3):.4f}")
print(f"P(X <= 3) = {X.cdf(3):.4f}")
print(f"P(X > 5)  = {X.sf(5):.4f}")   # sf = 1 - cdf
print(f"média {X.mean():.2f}, variância {X.var():.2f}")

rng = np.random.default_rng(seed=10)
amostra = X.rvs(size=100_000, random_state=rng)
print(f"simulado: P(X = 3) = {np.mean(amostra == 3):.4f}, "
      f"média {amostra.mean():.3f}")

fig, eixos = plt.subplots(1, 3, figsize=(6.4, 2.2), sharey=True)
for ax, p in zip(eixos, [0.1, 0.3, 0.5]):
    k = np.arange(11)
    ax.bar(k, stats.binom.pmf(k, 10, p), width=0.7)
    ax.set_title(f"n = 10, p = {p}".replace(".", ","))
    ax.set_xticks([0, 5, 10])
eixos[0].set_ylabel("P(X = k)")
fig.savefig("../figuras/cap07_binomial.pdf")
