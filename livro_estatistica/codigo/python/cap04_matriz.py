import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import _estilo

df = pd.read_csv("dados/diabetes.csv").drop(columns="sex")
R = df.corr()                    # todas as correlações, duas a duas
print(R.round(2))

fig, ax = plt.subplots(figsize=(4.2, 3.4))
rotulos = R.map(lambda v: f"{v:.2f}".replace(".", ","))  # vírgula decimal
sns.heatmap(R, annot=rotulos, fmt="", cmap="RdBu_r", vmin=-1, vmax=1,
            square=True, ax=ax, cbar_kws={"shrink": 0.8})
fig.savefig("../figuras/cap04_matriz.pdf")
