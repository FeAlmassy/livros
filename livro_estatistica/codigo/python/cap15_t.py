import pandas as pd
from scipy import stats

df = pd.read_csv("dados/diabetes.csv")
y1 = df.loc[df["sex"] == 1, "target"]
y2 = df.loc[df["sex"] == 2, "target"]
print(f"sexo 1: {y1.mean():.2f} (n={len(y1)}); "
      f"sexo 2: {y2.mean():.2f} (n={len(y2)})")
r = stats.ttest_ind(y1, y2, equal_var=False)          # teste de Welch
print(f"Welch: t = {r.statistic:.3f}, g.l. = {r.df:.1f}, p = {r.pvalue:.4f}")
ci = r.confidence_interval(0.95)
print(f"IC 95% da diferença: [{ci.low:.2f}, {ci.high:.2f}]")

# uma amostra: a pressão média é 90?
r1 = stats.ttest_1samp(df["bp"], popmean=90)
print(f"bp = 90? t = {r1.statistic:.3f}, p = {r1.pvalue:.2e}")
