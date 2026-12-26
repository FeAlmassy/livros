import matplotlib.pyplot as plt
import numpy as np
import _estilo

# médias de n tempos exponenciais com média 1 e desvio padrão 1
rng = np.random.default_rng(seed=15)
fig, ax = plt.subplots(figsize=(6.4, 2.5))
for n in [1, 4, 16, 64]:
    medias = rng.exponential(1.0, size=(50_000, n)).mean(axis=1)
    print(f"n = {n:2}: média das médias {medias.mean():.3f}, "
          f"dp {medias.std():.3f}  (1/√n = {1 / np.sqrt(n):.3f})")
    ax.hist(medias, bins=120, range=(0, 4), density=True,
            histtype="step", linewidth=1.2, label=f"n = {n}")
ax.set_xlabel("média de n valores"); ax.legend(frameon=False)
fig.savefig("../figuras/cap09_media.pdf")
