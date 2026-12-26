import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import _estilo

rng = np.random.default_rng(seed=18)
t = np.linspace(-4, 4, 200)
fig, eixos = plt.subplots(1, 4, figsize=(6.4, 2.0), sharey=True)
for ax, n in zip(eixos, [1, 2, 5, 30]):
    medias = rng.exponential(1.0, size=(100_000, n)).mean(axis=1)
    z = (medias - 1.0) / (1.0 / np.sqrt(n))        # padroniza: média 0, dp 1
    ax.hist(z, bins=80, range=(-4, 4), density=True)
    ax.plot(t, stats.norm.pdf(t), color=_estilo.LARANJA)
    ax.set_title(f"n = {n}"); ax.set_xticks([-2, 0, 2])
    print(f"n = {n:2}: assimetria {stats.skew(z):.3f}, "
          f"P(Z < 1,96) = {np.mean(z < 1.96):.4f}")
fig.savefig("../figuras/cap10_tcl.pdf")
