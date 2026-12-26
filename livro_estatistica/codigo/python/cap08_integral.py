import numpy as np
from scipy import integrate, stats

f = stats.expon(scale=1 / 2).pdf          # exponencial com taxa 2
area, _ = integrate.quad(f, 0, np.inf)
media, _ = integrate.quad(lambda t: t * f(t), 0, np.inf)
print(f"exponencial: área {area:.6f}, E[T] {media:.6f}")

g = stats.norm(170, 7).pdf
errada, _ = integrate.quad(g, -np.inf, np.inf)      # cuidado!
area = integrate.quad(g, -np.inf, 170)[0] + integrate.quad(g, 170, np.inf)[0]
p, _ = integrate.quad(g, 160, 180)
print(f"normal: área {errada:.6f} (de uma vez), {area:.6f} (cortando em 170)")
print(f"P(160 < X < 180) {p:.6f}")
