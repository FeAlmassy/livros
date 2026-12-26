import matplotlib.pyplot as plt
import numpy as np
import _estilo

def p_exata(n):
    """P(pelo menos dois fazem aniversário no mesmo dia), 365 dias."""
    p_distintos = np.prod((365 - np.arange(n)) / 365)
    return 1 - p_distintos

rng = np.random.default_rng(seed=7)
for n in [10, 23, 50]:
    dias = rng.integers(0, 365, size=(20_000, n))   # 20 000 turmas
    # repetição: menos dias distintos que pessoas
    rep = np.mean([len(np.unique(t)) < n for t in dias])
    print(f"n = {n}: exata {p_exata(n):.4f}, simulada {rep:.4f}")

ns = np.arange(1, 81)
fig, ax = plt.subplots(figsize=(6.4, 2.6))
ax.plot(ns, [p_exata(n) for n in ns])
ax.axhline(0.5, color="gray", linestyle="--", linewidth=1)
ax.axvline(23, color="gray", linestyle=":", linewidth=1)
ax.set_xlabel("pessoas na sala"); ax.set_ylabel("P(dia repetido)")
fig.savefig("../figuras/cap05_aniversario.pdf")
