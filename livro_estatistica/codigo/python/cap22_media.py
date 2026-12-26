import matplotlib.pyplot as plt
import numpy as np
import _estilo

# habilidade verdadeira + sorte em duas provas independentes
rng = np.random.default_rng(seed=39)
habilidade = rng.normal(0, 1, 10_000)
prova1 = habilidade + rng.normal(0, 1, 10_000)
prova2 = habilidade + rng.normal(0, 1, 10_000)
top = prova1 >= np.quantile(prova1, 0.9)
fundo = prova1 <= np.quantile(prova1, 0.1)
for nome, g in [("10% melhores", top), ("10% piores", fundo)]:
    print(f"{nome}: prova 1 {prova1[g].mean():+.2f}, prova 2 {prova2[g].mean():+.2f}")
print(f"correlação entre as provas: {np.corrcoef(prova1, prova2)[0, 1]:.2f}")

fig, ax = plt.subplots(figsize=(4.4, 3.2))
ax.scatter(prova1, prova2, s=2, alpha=0.15)
t = np.linspace(-5, 5, 2)
ax.plot(t, t, ":", color="gray", label="prova 2 = prova 1")
ax.plot(t, np.polyfit(prova1, prova2, 1)[0] * t, color=_estilo.LARANJA,
        label="regressão")
ax.set_xlabel("prova 1"); ax.set_ylabel("prova 2"); ax.set_aspect("equal")
ax.set_xlim(-5, 5); ax.set_ylim(-5, 5); ax.legend(frameon=False, fontsize=8)
fig.savefig("../figuras/cap22_media.pdf")
