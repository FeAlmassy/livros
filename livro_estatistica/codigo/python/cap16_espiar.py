import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import _estilo

# Testes A/A (sem efeito nenhum), olhando o p-valor a cada 500 usuários
rng = np.random.default_rng(seed=32)
n_max, passo, reps, p0 = 20_000, 500, 2000, 0.10
olhadas = np.arange(passo, n_max + 1, passo)

def pvalores(a, b):
    ca, cb = a.cumsum()[olhadas - 1], b.cumsum()[olhadas - 1]
    pa, pb, pc = ca / olhadas, cb / olhadas, (ca + cb) / (2 * olhadas)
    z = (pb - pa) / np.sqrt(pc * (1 - pc) * 2 / olhadas)
    return 2 * stats.norm.sf(np.abs(z))

espiando, no_fim, exemplo = 0, 0, None
for i in range(reps):
    p = pvalores(rng.random(n_max) < p0, rng.random(n_max) < p0)
    espiando += np.any(p < 0.05)               # para no primeiro p < 0,05
    no_fim += p[-1] < 0.05                     # só olha no final
    if exemplo is None and np.any(p < 0.05) and p[-1] > 0.3:
        exemplo = p                            # um caso que cruza e volta
print(f"falsos positivos olhando só no fim: {no_fim / reps:.3f}")
print(f"falsos positivos espiando {len(olhadas)} vezes: {espiando / reps:.3f}")

fig, ax = plt.subplots(figsize=(6.4, 2.4))
ax.plot(olhadas, exemplo); ax.axhline(0.05, color=_estilo.LARANJA, linestyle="--")
ax.set_yscale("log"); ax.set_xlabel("usuários por grupo"); ax.set_ylabel("p-valor")
fig.savefig("../figuras/cap16_espiar.pdf")
