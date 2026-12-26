import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import _estilo

df = pd.read_csv("dados/diabetes.csv")
df["alta"] = (df["target"] > df["target"].median()).astype(int)
m = smf.logit("alta ~ bmi + bp", data=df).fit(disp=0)
for nome in m.params.index:
    print(f"{nome:>9}: {m.params[nome]:8.4f} (ep {m.bse[nome]:.4f})")
rc = np.exp(m.params)                      # razões de chance
print(f"razões de chance: bmi {rc['bmi']:.3f}, bp {rc['bp']:.3f}")
novo = pd.DataFrame({"bmi": [22.0, 32.0], "bp": [90.0, 90.0]})
print("P(alta) com IMC 22 e 32:", m.predict(novo).round(3).tolist())

m1 = smf.logit("alta ~ bmi", data=df).fit(disp=0)   # só IMC, para o gráfico
fig, ax = plt.subplots(figsize=(6.4, 2.5))
rng = np.random.default_rng(seed=36)
ax.scatter(df["bmi"], df["alta"] + rng.uniform(-0.04, 0.04, len(df)), s=5, alpha=0.4)
grade = pd.DataFrame({"bmi": np.linspace(17, 43, 200)})
ax.plot(grade["bmi"], m1.predict(grade), color=_estilo.LARANJA, linewidth=2)
ax.set_xlabel("IMC"); ax.set_ylabel("P(progressão alta)")
fig.savefig("../figuras/cap20_logistica.pdf")
