import numpy as np
import pandas as pd

df = pd.read_csv("dados/diabetes.csv")
y, sexo = df["target"].to_numpy(), df["sex"].to_numpy()
obs = y[sexo == 1].mean() - y[sexo == 2].mean()

rng = np.random.default_rng(seed=29)
difs = np.empty(20_000)
for i in range(len(difs)):
    s = rng.permutation(sexo)          # embaralha os rótulos: H0 verdadeira
    difs[i] = y[s == 1].mean() - y[s == 2].mean()
print(f"diferença observada: {obs:.2f}")
print(f"p-valor de permutação: {np.mean(np.abs(difs) >= abs(obs)):.4f}")
