import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor

df = pd.read_csv("dados/diabetes_completo.csv")
X = sm.add_constant(df.drop(columns="target"))
vif = {c: variance_inflation_factor(X.values, j) for j, c in enumerate(X.columns)}
itens = [f"{c} {v:.1f}" for c, v in vif.items() if c != "const"]
for i in range(0, len(itens), 5):
    print("VIF: " + ", ".join(itens[i:i + 5]))
print(f"correlação s1-s2: {df['s1'].corr(df['s2']):.3f}")
m = sm.OLS(df["target"], X).fit()
for c in ["s1", "s2"]:
    print(f"{c}: coef {m.params[c]:.2f}, ep {m.bse[c]:.2f}")
