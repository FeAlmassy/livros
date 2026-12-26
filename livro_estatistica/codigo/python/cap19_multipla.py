import pandas as pd
import statsmodels.formula.api as smf

df = pd.read_csv("dados/diabetes.csv")
modelos = ["target ~ bmi", "target ~ bmi + bp", "target ~ bmi + bp + age + C(sex)"]
for k, formula in enumerate(modelos, start=1):
    m = smf.ols(formula, data=df).fit()
    print(f"modelo {k}: R² {m.rsquared:.3f}")
    coefs = m.params.drop("Intercept").rename({"C(sex)[T.2.0]": "sexo2"})
    print("  " + ", ".join(f"{nome} {v:.2f}" for nome, v in coefs.items()))
