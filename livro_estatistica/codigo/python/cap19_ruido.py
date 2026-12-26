import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
import _estilo

df = pd.read_csv("dados/diabetes.csv")
rng = np.random.default_rng(seed=35)
ruido = rng.normal(size=(len(df), 100))       # 100 colunas de puro ruído
base = df[["bmi", "bp"]].to_numpy()
ks, r2, r2aj = range(0, 101, 5), [], []
for k in ks:
    X = sm.add_constant(np.column_stack([base, ruido[:, :k]]))
    m = sm.OLS(df["target"], X).fit()
    r2.append(m.rsquared); r2aj.append(m.rsquared_adj)
for k in (0, 50, 100):
    i = k // 5
    print(f"{k:3} variáveis de ruído: R² {r2[i]:.3f}, R² ajustado {r2aj[i]:.3f}")

fig, ax = plt.subplots(figsize=(6.4, 2.4))
ax.plot(ks, r2, "o-", markersize=3, label="R²")
ax.plot(ks, r2aj, "o-", markersize=3, label="R² ajustado")
ax.set_xlabel("variáveis de puro ruído acrescentadas"); ax.legend(frameon=False)
fig.savefig("../figuras/cap19_ruido.pdf")
