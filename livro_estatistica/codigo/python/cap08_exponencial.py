import numpy as np
from scipy import stats

# tempo entre chegadas de clientes: em média 3 por hora -> taxa 3/h
T = stats.expon(scale=1 / 3)              # scipy usa a escala = 1/taxa
print(f"média {T.mean():.4f} h = {60 * T.mean():.0f} min")
print(f"P(T > 30 min) = {T.sf(0.5):.4f}   (e^(-1.5) = {np.exp(-1.5):.4f})")
print(f"mediana {60 * T.median():.1f} min")

# falta de memória: P(T > 1,5 | T > 1) = P(T > 0,5)
print(f"P(T > 1,5 | T > 1) = {T.sf(1.5) / T.sf(1.0):.4f}")

rng = np.random.default_rng(seed=13)
amostra = T.rvs(size=100_000, random_state=rng)
print(f"simulado: média {60 * amostra.mean():.2f} min, "
      f"P(T > 30 min) {np.mean(amostra > 0.5):.4f}")
