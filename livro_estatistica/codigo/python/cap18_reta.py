import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import _estilo

df = pd.read_csv("dados/diabetes.csv")
x, y = df["bmi"].to_numpy(), df["target"].to_numpy()

b = np.cov(x, y)[0, 1] / x.var(ddof=1)        # inclinação = cov / var
a = y.mean() - b * x.mean()                   # a reta passa por (média x, média y)
print(f"fórmulas:   a = {a:.3f}, b = {b:.3f}")
print("np.polyfit: b = {:.3f}, a = {:.3f}".format(*np.polyfit(x, y, 1)))
residuos = y - (a + b * x)
r2 = 1 - np.sum(residuos**2) / np.sum((y - y.mean()) ** 2)
print(f"R² = {r2:.4f};  r² = {np.corrcoef(x, y)[0, 1] ** 2:.4f}")

fig, ax = plt.subplots(figsize=(6.4, 2.8))
ax.scatter(x, y, s=6, alpha=0.5)
grade = np.array([x.min(), x.max()])
ax.plot(grade, a + b * grade, color=_estilo.LARANJA, linewidth=2)
for i in range(0, len(x), 9):                 # alguns resíduos, para ilustrar
    ax.plot([x[i], x[i]], [y[i], a + b * x[i]], color="gray", linewidth=0.6)
ax.set_xlabel("IMC"); ax.set_ylabel("progressão")
fig.savefig("../figuras/cap18_reta.pdf")
