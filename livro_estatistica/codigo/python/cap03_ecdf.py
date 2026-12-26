import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import _estilo

x = np.sort(pd.read_csv("dados/diabetes.csv")["bmi"].to_numpy())
F = np.arange(1, len(x) + 1) / len(x)   # fração dos valores <= x[i]

fig, ax = plt.subplots(figsize=(6.4, 2.6))
ax.step(x, F, where="post")
ax.set_xlabel("IMC"); ax.set_ylabel("fração acumulada")
fig.savefig("../figuras/cap03_ecdf.pdf")

for c in [25, 30, 35]:
    print(f"F({c}) = {np.mean(x <= c):.3f}")
