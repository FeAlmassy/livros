import matplotlib.pyplot as plt
import pandas as pd
import _estilo

x = pd.read_csv("dados/diabetes.csv")["bmi"]

fig, eixos = plt.subplots(1, 3, sharey=False)
for ax, k in zip(eixos, [5, 20, 80]):
    ax.hist(x, bins=k, edgecolor="white", linewidth=0.3)
    ax.set_title(f"{k} classes")
    ax.set_xlabel("IMC")
eixos[0].set_ylabel("pacientes")
fig.savefig("../figuras/cap03_classes.pdf")

# regra de Freedman-Diaconis: largura = 2 IQR / n^(1/3)
iqr = x.quantile(0.75) - x.quantile(0.25)
print(f"Freedman-Diaconis: largura {2 * iqr / len(x) ** (1/3):.2f}")
