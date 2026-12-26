import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import _estilo

df = pd.read_csv("dados/diabetes.csv")
fig, eixos = plt.subplots(1, 2, figsize=(6.4, 2.8))
for ax, col, nome in zip(eixos, ["bp", "target"], ["pressão", "progressão"]):
    stats.probplot(df[col], dist="norm", plot=ax)
    ax.set_title(nome); ax.set_xlabel("quantis da normal")
    ax.set_ylabel("quantis dos dados")
    pontos, reta = ax.get_lines()
    pontos.set(markersize=2.5, alpha=0.6, color=_estilo.AZUL)
    reta.set(color=_estilo.LARANJA)
fig.savefig("../figuras/cap08_qq.pdf")

for col in ["bp", "target"]:
    x = np.sort(df[col]); n = len(x)
    z = stats.norm.ppf((np.arange(1, n + 1) - 0.5) / n)
    print(f"{col}: correlação do Q-Q = {np.corrcoef(z, x)[0, 1]:.4f}")
