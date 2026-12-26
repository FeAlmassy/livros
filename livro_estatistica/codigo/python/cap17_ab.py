import numpy as np
import pandas as pd

df = pd.read_csv("dados/ab.csv")
r = df.groupby("grupo")["converteu"].agg(["sum", "count"])
rng = np.random.default_rng(seed=33)
S = 200_000
# posteriori Beta(1 + conversões, 1 + não conversões) para cada grupo
pa = rng.beta(1 + r.loc[0, "sum"], 1 + r.loc[0, "count"] - r.loc[0, "sum"], S)
pb = rng.beta(1 + r.loc[1, "sum"], 1 + r.loc[1, "count"] - r.loc[1, "sum"], S)
lift = pb / pa - 1
print(f"P(B > A) = {np.mean(pb > pa):.4f}")
print(f"lift: mediana {np.median(lift):.1%}, "
      f"IC 95% [{np.percentile(lift, 2.5):.1%}, {np.percentile(lift, 97.5):.1%}]")
perda = np.mean(np.maximum(pa - pb, 0))       # quanto se perde, em média
print(f"perda esperada se escolher B: {perda:.1e}")
