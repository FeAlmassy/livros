import numpy as np
from scipy import stats

n, p = 100, 0.5
X = stats.binom(n, p)
mu, dp = n * p, np.sqrt(n * p * (1 - p))
N = stats.norm(mu, dp)

print(f"exata:                  P(X <= 45) = {X.cdf(45):.4f}")
print(f"normal, sem correção:   {N.cdf(45):.4f}")
print(f"normal, com correção:   {N.cdf(45.5):.4f}")
