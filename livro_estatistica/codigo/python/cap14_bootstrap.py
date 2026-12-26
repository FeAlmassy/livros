import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import _estilo

y = pd.read_csv("dados/diabetes.csv")["target"].to_numpy()
rng = np.random.default_rng(seed=27)
B = 10_000
# reamostrar COM reposição, do mesmo tamanho, e recalcular a mediana
boot = np.array([np.median(rng.choice(y, size=len(y))) for _ in range(B)])
print(f"mediana: {np.median(y):.1f}, EP bootstrap {boot.std(ddof=1):.2f}")
a, b = np.percentile(boot, [2.5, 97.5])
print(f"IC 95% percentil: [{a:.1f}, {b:.1f}]")
res = stats.bootstrap((y,), np.median, n_resamples=B, method="percentile",
                      random_state=27)
ci = res.confidence_interval
print(f"scipy.stats.bootstrap: [{ci.low:.1f}, {ci.high:.1f}]")

fig, ax = plt.subplots(figsize=(6.4, 2.3))
ax.hist(boot, bins=40)
for v in (a, b):
    ax.axvline(v, color=_estilo.LARANJA, linestyle="--")
ax.set_xlabel("mediana de uma reamostra")
fig.savefig("../figuras/cap14_bootstrap.pdf")
