import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy import stats
import _estilo

y = pd.read_csv("dados/diabetes.csv")["target"]

fig, ax = plt.subplots()
sns.histplot(y, stat="density", binwidth=25, ax=ax, alpha=0.35)
sns.kdeplot(y, ax=ax, linewidth=2, color=_estilo.LARANJA)
ax.set_xlabel("progressão da doença")
fig.savefig("../figuras/cap03_kde.pdf")

kde = stats.gaussian_kde(y)           # janela pela regra de Scott
h = kde.factor * y.std(ddof=1)
print(f"janela h = {h:.2f}")
for t in [50, 100, 150, 200, 300]:
    print(f"densidade em {t}: {kde(t)[0]:.6f}")
