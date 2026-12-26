import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import _estilo

media = [0, 0]
rng = np.random.default_rng(seed=14)
fig, eixos = plt.subplots(1, 3, figsize=(6.4, 2.3), sharey=True)
g = np.linspace(-3, 3, 120)
gx, gy = np.meshgrid(g, g)
for ax, rho in zip(eixos, [0.0, 0.6, -0.9]):
    S = np.array([[1, rho], [rho, 1]])          # matriz de covariância
    z = rng.multivariate_normal(media, S, size=400)
    dens = stats.multivariate_normal(media, S).pdf(np.dstack([gx, gy]))
    ax.scatter(z[:, 0], z[:, 1], s=3, alpha=0.35)
    ax.contour(gx, gy, dens, levels=4, colors=_estilo.LARANJA,
               linewidths=0.9)
    ax.set_title(f"ρ = {rho}".replace(".", ",")); ax.set_aspect("equal")
fig.savefig("../figuras/cap09_normal2d.pdf")

S = np.array([[4.0, 3.0], [3.0, 9.0]])          # dp 2 e 3, cov 3
z = rng.multivariate_normal([10, 20], S, size=100_000)
print("covariância amostral:\n", np.cov(z.T).round(2))
print(f"correlação: {np.corrcoef(z.T)[0, 1]:.3f}  (teórica {3 / 6:.3f})")
