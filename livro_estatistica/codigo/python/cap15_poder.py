import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from statsmodels.stats.power import TTestIndPower
import _estilo

# dois grupos com dp 1 e diferença verdadeira d = 0,3 (efeito "pequeno")
rng = np.random.default_rng(seed=30)
d, ns = 0.3, np.array([20, 50, 100, 175, 300])
poder_sim = []
for n in ns:
    a = rng.normal(0, 1, (4000, n)); b = rng.normal(d, 1, (4000, n))
    p = stats.ttest_ind(a, b, axis=1).pvalue
    poder_sim.append(np.mean(p < 0.05))
analise = TTestIndPower()
for n, ps in zip(ns, poder_sim):
    formula = analise.power(d, nobs1=n, alpha=0.05)
    print(f"n = {n:3}: simulado {ps:.3f}, fórmula {formula:.3f}")
print(f"n para 80% de poder: {analise.solve_power(d, power=0.8, alpha=0.05):.0f}")

fig, ax = plt.subplots(figsize=(6.4, 2.5))
grade = np.arange(5, 401)
ax.plot(grade, analise.power(d, nobs1=grade, alpha=0.05))
ax.plot(ns, poder_sim, "o", color=_estilo.LARANJA)
ax.axhline(0.8, color="gray", linestyle=":")
ax.set_xlabel("n por grupo"); ax.set_ylabel("poder")
fig.savefig("../figuras/cap15_poder.pdf")
