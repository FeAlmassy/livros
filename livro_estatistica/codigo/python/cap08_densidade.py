import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import _estilo

# histogramas "de densidade" de 100 000 valores, com classes cada vez menores
rng = np.random.default_rng(seed=12)
x = rng.normal(170, 7, size=100_000)          # alturas, em cm
t = np.linspace(140, 200, 400)

fig, eixos = plt.subplots(1, 3, figsize=(6.4, 2.2), sharey=True)
for ax, k in zip(eixos, [8, 30, 120]):
    ax.hist(x, bins=k, range=(140, 200), density=True, edgecolor="white",
            linewidth=0.3)
    ax.plot(t, stats.norm.pdf(t, 170, 7), color=_estilo.LARANJA)
    ax.set_title(f"{k} classes"); ax.set_xticks([150, 170, 190])
eixos[0].set_ylabel("densidade")
fig.savefig("../figuras/cap08_densidade.pdf")

# área de cada barra = fração dos dados; soma das áreas = 1
alturas, bordas = np.histogram(x, bins=30, range=(140, 200), density=True)
print(f"soma das áreas: {np.sum(alturas * np.diff(bordas)):.4f}")
