import numpy as np
from scipy import optimize, stats

rng = np.random.default_rng(seed=25)
t = rng.exponential(scale=1 / 3.0, size=50)      # taxa verdadeira 3

def menos_logL(taxa):                            # -log L, para minimizar
    return -np.sum(stats.expon.logpdf(t, scale=1 / taxa))

res = optimize.minimize_scalar(menos_logL, bounds=(0.01, 20), method="bounded")
print(f"EMV numérico:    {res.x:.4f}")
print(f"fórmula 1/média: {1 / t.mean():.4f}")
loc, escala = stats.expon.fit(t, floc=0)         # o scipy também ajusta
print(f"stats.expon.fit: {1 / escala:.4f}")
