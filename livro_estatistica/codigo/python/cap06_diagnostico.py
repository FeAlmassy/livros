import numpy as np

prev, sens, espec = 0.01, 0.99, 0.95

# fórmula de Bayes
p_pos = sens * prev + (1 - espec) * (1 - prev)    # probabilidade total
print(f"P(+) = {p_pos:.4f}, P(D | +) = {sens * prev / p_pos:.4f}")

# simulação: um milhão de pessoas
rng = np.random.default_rng(seed=8)
doente = rng.random(1_000_000) < prev
u = rng.random(1_000_000)
positivo = np.where(doente, u < sens, u < 1 - espec)
print(f"positivos: {positivo.sum()}, doentes entre eles: "
      f"{(doente & positivo).sum()}")
print(f"simulado: P(D | +) = {doente[positivo].mean():.4f}")
