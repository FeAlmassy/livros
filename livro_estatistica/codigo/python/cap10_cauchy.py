import numpy as np

rng = np.random.default_rng(seed=17)
normal = rng.standard_normal(1_000_000)
cauchy = rng.standard_cauchy(1_000_000)    # sem média: caudas pesadíssimas

for k in [100, 10_000, 1_000_000]:
    print(f"n = {k:>9}: média normal {normal[:k].mean():8.4f}   "
          f"média Cauchy {cauchy[:k].mean():8.4f}")
print(f"maior |valor| Cauchy: {np.abs(cauchy).max():.0f}")
