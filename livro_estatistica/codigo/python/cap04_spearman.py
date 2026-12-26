import numpy as np
from scipy import stats

rng = np.random.default_rng(seed=4)
x = rng.uniform(0, 10, size=20)
y = x + rng.normal(0, 1, size=20)     # y acompanha x, com ruído

print(f"sem atípico: Pearson {stats.pearsonr(x, y)[0]:.3f}, "
      f"Spearman {stats.spearmanr(x, y)[0]:.3f}")
y[0] = -60                            # um único valor absurdo
print(f"com atípico: Pearson {stats.pearsonr(x, y)[0]:.3f}, "
      f"Spearman {stats.spearmanr(x, y)[0]:.3f}")
np.savetxt("dados/spearman.csv", np.c_[x, y], delimiter=",",
           header="x,y", comments="")
