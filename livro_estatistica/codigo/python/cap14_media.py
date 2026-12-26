import numpy as np
import pandas as pd
from scipy import stats

bp = pd.read_csv("dados/diabetes.csv")["bp"]
amostra = bp.sample(25, random_state=3)          # finja que só temos 25
n, m, ep = len(amostra), amostra.mean(), stats.sem(amostra)
amostra.to_frame().to_csv("dados/cap14_amostra.csv", index=False)
baixo, alto = stats.t.interval(0.95, df=n - 1, loc=m, scale=ep)
print(f"n = {n}: média {m:.2f}, EP {ep:.2f}")
print(f"IC 95% (t):  [{baixo:.2f}, {alto:.2f}]")
print(f"média dos 442: {bp.mean():.2f}")
