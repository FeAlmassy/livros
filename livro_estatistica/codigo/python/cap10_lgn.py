import matplotlib.pyplot as plt
import numpy as np
import _estilo

rng = np.random.default_rng(seed=16)
n = np.arange(1, 5001)
dados = rng.integers(1, 7, size=(20, 5000))        # 20 sequências de dados
medias = dados.cumsum(axis=1) / n                  # média acumulada

sigma = np.sqrt(35 / 12)                           # dp de um dado
fig, ax = plt.subplots(figsize=(6.4, 2.8))
ax.plot(n, medias.T, linewidth=0.6, alpha=0.6, color=_estilo.AZUL)
ax.plot(n, 3.5 + 2 * sigma / np.sqrt(n), "--", color=_estilo.LARANJA)
ax.plot(n, 3.5 - 2 * sigma / np.sqrt(n), "--", color=_estilo.LARANJA)
ax.set_xscale("log"); ax.set_ylim(1, 6)
ax.set_xlabel("número de lançamentos"); ax.set_ylabel("média acumulada")
fig.savefig("../figuras/cap10_lgn.pdf")

for k in [10, 100, 1000, 5000]:  # fração das 20 longe da média
    longe = np.mean(np.abs(medias[:, k - 1] - 3.5) > 0.1)
    print(f"n = {k:4}: fração a mais de 0,1 de 3,5: {longe:.2f}")
