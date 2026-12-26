import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import _estilo

# posteriori de p com priori Beta(2, 2) e 7 caras em 10, SEM usar a fórmula
k, n = 7, 10
def log_post(p):                    # log(priori x verossimilhança), sem constante
    if not 0 < p < 1:
        return -np.inf
    return np.log(p * (1 - p)) + k * np.log(p) + (n - k) * np.log(1 - p)

rng = np.random.default_rng(seed=34)
cadeia, p = np.empty(50_000), 0.5
for i in range(len(cadeia)):
    prop = p + rng.normal(0, 0.15)                 # proposta perto do atual
    if np.log(rng.random()) < log_post(prop) - log_post(p):
        p = prop                                   # aceita
    cadeia[i] = p
amostra = cadeia[1000:]                            # descarta o aquecimento
exata = stats.beta(2 + k, 2 + n - k)
print(f"média: MCMC {amostra.mean():.4f}, exata {exata.mean():.4f}")
print(f"IC 95%: MCMC [{np.percentile(amostra, 2.5):.3f}, "
      f"{np.percentile(amostra, 97.5):.3f}], exato "
      f"[{exata.ppf(0.025):.3f}, {exata.ppf(0.975):.3f}]")

fig, eixos = plt.subplots(1, 2, figsize=(6.4, 2.3))
eixos[0].plot(cadeia[:500], linewidth=0.8); eixos[0].set_title("primeiros 500 passos")
eixos[1].hist(amostra, bins=60, density=True)
t = np.linspace(0, 1, 200)
eixos[1].plot(t, exata.pdf(t), color=_estilo.LARANJA)
eixos[1].set_title("amostra x exata")
fig.savefig("../figuras/cap17_metropolis.pdf")
