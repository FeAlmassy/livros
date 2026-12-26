import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import _estilo

# 7 caras em 10 lançamentos: qual p torna isso mais provável?
k, n = 7, 10
p = np.linspace(0.001, 0.999, 999)
L = stats.binom.pmf(k, n, p)            # verossimilhança L(p)
print(f"p que maximiza L: {p[np.argmax(L)]:.3f}  (k/n = {k / n})")
for q in [0.5, 0.7, 0.9]:
    print(f"L({q}) = {stats.binom.pmf(k, n, q):.4f}")

fig, eixos = plt.subplots(1, 2, figsize=(6.4, 2.4))
eixos[0].plot(p, L); eixos[0].set_title("L(p)")
eixos[1].plot(p, np.log(L)); eixos[1].set_title("log L(p)")
eixos[1].set_ylim(-12, 0)
for ax in eixos:
    ax.axvline(0.7, color=_estilo.LARANJA, linestyle=":"); ax.set_xlabel("p")
fig.savefig("../figuras/cap13_moeda.pdf")
