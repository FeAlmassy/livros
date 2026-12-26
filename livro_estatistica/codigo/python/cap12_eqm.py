import matplotlib.pyplot as plt
import numpy as np
import _estilo

# Estimar mu com c * (média), para 0 <= c <= 1.5.
mu, sigma, n = 2.0, 4.0, 10
c = np.linspace(0, 1.5, 151)
vies2 = ((c - 1) * mu) ** 2
var = c**2 * sigma**2 / n
eqm = vies2 + var
melhor = c[np.argmin(eqm)]
print(f"c que minimiza o EQM: {melhor:.2f}  "
      f"(fórmula {mu**2 / (mu**2 + sigma**2 / n):.2f})")
print(f"EQM em c = 1: {eqm[c == 1][0]:.3f};  no melhor c: {eqm.min():.3f}")

fig, ax = plt.subplots(figsize=(6.4, 2.6))
ax.plot(c, vies2, label="viés²"); ax.plot(c, var, label="variância")
ax.plot(c, eqm, color="black", linewidth=1.6, label="EQM")
ax.axvline(melhor, color="gray", linestyle=":")
ax.set_xlabel("c")
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0.18, 1.0))
fig.savefig("../figuras/cap12_eqm.pdf")
