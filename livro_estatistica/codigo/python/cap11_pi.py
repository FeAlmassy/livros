import matplotlib.pyplot as plt
import numpy as np
import _estilo

rng = np.random.default_rng(seed=19)
for n in [100, 10_000, 1_000_000]:
    x, y = rng.random(n), rng.random(n)
    dentro = x**2 + y**2 <= 1                 # dentro do quarto de círculo
    p = dentro.mean()
    ep = np.sqrt(p * (1 - p) / n)             # erro padrão da proporção
    print(f"n = {n:>9}: pi ~ {4 * p:.4f}  +- {4 * 1.96 * ep:.4f}")

x, y = rng.random(1000), rng.random(1000)
dentro = x**2 + y**2 <= 1
fig, ax = plt.subplots(figsize=(3, 3))
ax.scatter(x[dentro], y[dentro], s=2, color=_estilo.AZUL)
ax.scatter(x[~dentro], y[~dentro], s=2, color=_estilo.LARANJA)
t = np.linspace(0, np.pi / 2, 100)
ax.plot(np.cos(t), np.sin(t), color="black", linewidth=0.8)
ax.set_aspect("equal"); ax.set_xticks([0, 1]); ax.set_yticks([0, 1])
fig.savefig("../figuras/cap11_pi.pdf")
