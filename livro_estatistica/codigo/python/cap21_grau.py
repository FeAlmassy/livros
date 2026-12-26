import matplotlib.pyplot as plt
import numpy as np
import _estilo

# um mundo conhecido: y = sen(3x) + ruído, com x em [-1, 1]
rng = np.random.default_rng(seed=37)
def amostra(n):
    x = rng.uniform(-1, 1, n)
    return x, np.sin(3 * x) + rng.normal(0, 0.3, n)
x_tr, y_tr = amostra(30)                       # treino: 30 pontos
x_te, y_te = amostra(1000)                     # teste: dados novos
np.savetxt("dados/cap21_treino.csv", np.c_[x_tr, y_tr], delimiter=",",
           header="x,y", comments="")
np.savetxt("dados/cap21_teste.csv", np.c_[x_te, y_te], delimiter=",",
           header="x,y", comments="")

graus, eqm_tr, eqm_te = range(1, 16), [], []
for g in graus:
    coef = np.polyfit(x_tr, y_tr, g)
    eqm_tr.append(np.mean((y_tr - np.polyval(coef, x_tr)) ** 2))
    eqm_te.append(np.mean((y_te - np.polyval(coef, x_te)) ** 2))
for g in (1, 3, 5, 10, 15):
    print(f"grau {g:2}: EQM treino {eqm_tr[g - 1]:.3f}, teste {eqm_te[g - 1]:.3f}")

fig, eixos = plt.subplots(1, 2, figsize=(6.4, 2.5))
eixos[0].plot(graus, eqm_tr, "o-", markersize=3, label="treino")
eixos[0].plot(graus, eqm_te, "o-", markersize=3, label="teste")
eixos[0].set_yscale("log"); eixos[0].set_xlabel("grau do polinômio")
eixos[0].set_title("EQM"); eixos[0].legend(frameon=False)
t = np.linspace(-1, 1, 300)
eixos[1].scatter(x_tr, y_tr, s=8, color="black")
for g, estilo in [(1, ":"), (3, "-"), (15, "--")]:
    ajuste = np.polyval(np.polyfit(x_tr, y_tr, g), t)
    eixos[1].plot(t, ajuste, estilo, label=f"grau {g}")
eixos[1].set_ylim(-2, 2); eixos[1].legend(frameon=False, fontsize=7)
fig.savefig("../figuras/cap21_grau.pdf")
