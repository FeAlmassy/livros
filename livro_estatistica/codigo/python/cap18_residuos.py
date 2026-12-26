import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
import _estilo

df = pd.read_csv("dados/diabetes.csv")
modelo = smf.ols("target ~ bmi", data=df).fit()
ajustado, res = modelo.fittedvalues, modelo.resid

fig, eixos = plt.subplots(1, 2, figsize=(6.4, 2.5))
eixos[0].scatter(ajustado, res, s=5, alpha=0.5)
eixos[0].axhline(0, color=_estilo.LARANJA)
eixos[0].set_xlabel("valor ajustado"); eixos[0].set_ylabel("resíduo")
stats.probplot(res, plot=eixos[1]); eixos[1].set_title("Q-Q dos resíduos")
pontos, reta = eixos[1].get_lines()
pontos.set(markersize=2.5, alpha=0.6, color=_estilo.AZUL)
reta.set(color=_estilo.LARANJA)
eixos[1].set_xlabel("quantis teóricos"); eixos[1].set_ylabel("")
fig.savefig("../figuras/cap18_residuos.pdf")

metade = ajustado < np.median(ajustado)        # a variância muda com o nível?
print(f"dp dos resíduos, metade de baixo: {res[metade].std(ddof=0):.1f}")
print(f"dp dos resíduos, metade de cima:  {res[~metade].std(ddof=0):.1f}")
print(f"média dos resíduos: {res.mean():.2e}")
