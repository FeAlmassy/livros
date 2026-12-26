import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import _estilo

# 100 amostras de 20 valores de N(50, 10²); um intervalo de 95% por amostra
rng = np.random.default_rng(seed=26)
mu, n, reps = 50, 20, 100
x = rng.normal(mu, 10, size=(reps, n))
m, ep = x.mean(axis=1), x.std(axis=1, ddof=1) / np.sqrt(n)
t = stats.t.ppf(0.975, df=n - 1)
baixo, alto = m - t * ep, m + t * ep
acerta = (baixo <= mu) & (mu <= alto)
print(f"intervalos que contêm mu: {acerta.sum()} de {reps}")

x = rng.normal(mu, 10, size=(100_000, n))      # com muito mais repetições
m, ep = x.mean(axis=1), x.std(axis=1, ddof=1) / np.sqrt(n)
print(f"cobertura em 100 000: {np.mean(np.abs(m - mu) <= t * ep):.4f}")
z = 1.96                                       # e se usássemos a normal?
print(f"cobertura com 1,96 no lugar de t: {np.mean(np.abs(m - mu) <= z * ep):.4f}")

fig, ax = plt.subplots(figsize=(6.4, 2.6))
k = np.arange(reps)
cores = np.where(acerta, _estilo.AZUL, _estilo.LARANJA)
ax.vlines(k, baixo, alto, colors=cores, linewidth=1.1)
ax.axhline(mu, color="black", linewidth=0.8)
ax.set_xlabel("amostra"); ax.set_ylabel("intervalo")
fig.savefig("../figuras/cap14_cobertura.pdf")
