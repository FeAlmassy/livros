import numpy as np
from scipy import stats

rng = np.random.default_rng(seed=25)
t = rng.exponential(scale=1 / 3.0, size=50)      # os mesmos dados de antes
logL = lambda taxa: np.sum(stats.expon.logpdf(t, scale=1 / taxa))

emv, h = 1 / t.mean(), 1e-4
curv = -(logL(emv + h) - 2 * logL(emv) + logL(emv - h)) / h**2
print(f"curvatura -l''(EMV) = {curv:.3f}  (fórmula n/taxa² = {50 / emv**2:.3f})")
print(f"erro padrão = 1/raiz(curvatura) = {1 / np.sqrt(curv):.4f}")
print(f"intervalo aproximado de 95%: "
      f"[{emv - 1.96 / np.sqrt(curv):.2f}, {emv + 1.96 / np.sqrt(curv):.2f}]")
