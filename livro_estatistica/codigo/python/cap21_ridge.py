import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import Lasso, LassoCV, RidgeCV
from sklearn.model_selection import PredefinedSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
import _estilo

df = pd.read_csv("dados/diabetes_completo.csv")
X, y = df.drop(columns="target"), df["target"]
cv = PredefinedSplit(np.arange(len(df)) % 5)
alfas = np.logspace(-3, 3, 61)

ridge = make_pipeline(StandardScaler(), RidgeCV(alphas=alfas, cv=cv)).fit(X, y)
print(f"ridge: melhor alfa {ridge[-1].alpha_:.2f}")
lasso = make_pipeline(StandardScaler(), LassoCV(alphas=alfas, cv=cv)).fit(X, y)
coef = pd.Series(lasso[-1].coef_, index=X.columns)
print(f"lasso: melhor alfa {lasso[-1].alpha_:.2f}")
print("  coeficientes zerados:", ", ".join(coef[coef == 0].index))

Xp = StandardScaler().fit_transform(X)        # o caminho dos coeficientes do lasso
caminho = np.array([Lasso(alpha=a).fit(Xp, y).coef_ for a in alfas])
fig, ax = plt.subplots(figsize=(6.4, 2.7))
cores = plt.cm.tab10(np.arange(10))
for j, nome in enumerate(X.columns):
    ax.plot(alfas, caminho[:, j], linewidth=1.1, color=cores[j], label=nome)
ax.set_xscale("log"); ax.axvline(lasso[-1].alpha_, color="gray", linestyle=":")
ax.set_xlabel("alfa (força da penalidade)"); ax.set_ylabel("coeficiente")
ax.legend(frameon=False, fontsize=7, ncol=2, loc="lower right")
fig.savefig("../figuras/cap21_lasso.pdf")
