import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.proportion import (confint_proportions_2indep,
                                          proportions_ztest)

df = pd.read_csv("dados/ab.csv")
resumo = df.groupby("grupo")["converteu"].agg(["sum", "count", "mean"])
print(resumo.round(4))
conv, n = resumo["sum"].to_numpy(), resumo["count"].to_numpy()

# alocação: a divisão 50/50 aconteceu mesmo? (teste de "SRM")
print(f"SRM: p = {stats.chisquare(n).pvalue:.3f}")
z, p = proportions_ztest(conv[::-1], n[::-1])      # B contra A
print(f"z = {z:.3f}, p = {p:.4f}")
a, b = confint_proportions_2indep(conv[1], n[1], conv[0], n[0])
print(f"IC 95% de pB - pA: [{a:.4f}, {b:.4f}]")
print(f"lift relativo: {resumo['mean'][1] / resumo['mean'][0] - 1:.1%}")
