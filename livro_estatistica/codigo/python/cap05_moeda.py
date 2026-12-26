import matplotlib.pyplot as plt
import numpy as np
import _estilo

rng = np.random.default_rng(seed=5)
caras = rng.integers(0, 2, size=10_000)      # 1 = cara, 0 = coroa
n = np.arange(1, caras.size + 1)
prop = caras.cumsum() / n                    # fração de caras até cada n

for k in [10, 100, 1000, 10_000]:
    print(f"n = {k:>6}: fração de caras {prop[k - 1]:.4f}")

fig, ax = plt.subplots(figsize=(6.4, 2.6))
ax.plot(n, prop, linewidth=1)
ax.axhline(0.5, color="gray", linestyle="--", linewidth=1)
ax.set_xscale("log"); ax.set_ylim(0, 1)
ax.set_xlabel("número de lançamentos (escala log)")
ax.set_ylabel("fração de caras")
fig.savefig("../figuras/cap05_moeda.pdf")
