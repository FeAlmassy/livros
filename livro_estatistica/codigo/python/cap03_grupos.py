import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import _estilo

df = pd.read_csv("dados/diabetes.csv")
df["grupo"] = df["sex"].map({1.0: "sexo 1", 2.0: "sexo 2"})

fig, eixos = plt.subplots(1, 2, figsize=(6.4, 2.8))
sns.boxplot(df, x="grupo", y="bmi", ax=eixos[0], width=0.5,
            order=["sexo 1", "sexo 2"])
sns.scatterplot(df, x="bmi", y="target", ax=eixos[1], s=10, alpha=0.6)
eixos[0].set_xlabel(""); eixos[0].set_ylabel("IMC")
eixos[1].set_xlabel("IMC")
eixos[1].set_ylabel("progressão")
fig.savefig("../figuras/cap03_grupos.pdf")

print(df.groupby("grupo")["bmi"].describe().round(2).T)
