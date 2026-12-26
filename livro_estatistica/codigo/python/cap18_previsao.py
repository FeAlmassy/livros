import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import _estilo

df = pd.read_csv("dados/diabetes.csv")
modelo = smf.ols("target ~ bmi", data=df).fit()
novo = pd.DataFrame({"bmi": [30.0]})
pr = modelo.get_prediction(novo).summary_frame(alpha=0.05)
print(f"previsão para IMC 30: {pr['mean'][0]:.1f}")
print(f"IC da média:      [{pr['mean_ci_lower'][0]:.1f}, {pr['mean_ci_upper'][0]:.1f}]")
print(f"int. de previsão: [{pr['obs_ci_lower'][0]:.1f}, {pr['obs_ci_upper'][0]:.1f}]")

grade = pd.DataFrame({"bmi": np.linspace(18, 43, 100)})
g = modelo.get_prediction(grade).summary_frame(alpha=0.05)
fig, ax = plt.subplots(figsize=(6.4, 2.8))
ax.scatter(df["bmi"], df["target"], s=5, alpha=0.4)
ax.plot(grade["bmi"], g["mean"], color=_estilo.LARANJA)
ax.fill_between(grade["bmi"], g["mean_ci_lower"], g["mean_ci_upper"],
                color=_estilo.LARANJA, alpha=0.45, label="IC da reta")
ax.fill_between(grade["bmi"], g["obs_ci_lower"], g["obs_ci_upper"],
                color="gray", alpha=0.2, label="intervalo de previsão")
ax.set_xlabel("IMC"); ax.set_ylabel("progressão"); ax.legend(frameon=False)
fig.savefig("../figuras/cap18_previsao.pdf")
