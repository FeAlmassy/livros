import pandas as pd
import statsmodels.formula.api as smf

df = pd.read_csv("dados/diabetes.csv")
modelo = smf.ols("target ~ bmi", data=df).fit()
for nome in modelo.params.index:
    print(f"{nome:>9}: {modelo.params[nome]:9.4f} (ep {modelo.bse[nome]:.4f}), "
          f"p {modelo.pvalues[nome]:.1e}")
print(modelo.conf_int().round(3).rename(columns={0: "2,5%", 1: "97,5%"}))
print(f"sigma estimado: {modelo.mse_resid ** 0.5:.2f}")
