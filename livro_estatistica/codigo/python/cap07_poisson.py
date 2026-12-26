import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import _estilo

# 1000 clientes, cada um compra com chance 0,003: binomial ou Poisson?
B = stats.binom(n=1000, p=0.003)
P = stats.poisson(mu=3)               # lambda = n p = 3
for k in range(7):
    print(f"k = {k}: binomial {B.pmf(k):.5f}   Poisson {P.pmf(k):.5f}")
print(f"P(X >= 8) pela Poisson: {P.sf(7):.4f}")

fig, ax = plt.subplots(figsize=(6.4, 2.4))
k = np.arange(15)
for lam in [1, 3, 7]:
    ax.plot(k, stats.poisson.pmf(k, lam), "o-", markersize=4,
            label=f"λ = {lam}")
ax.set_xlabel("k"); ax.set_ylabel("P(X = k)"); ax.legend(frameon=False)
fig.savefig("../figuras/cap07_poisson.pdf")
