import numpy as np
import pandas as pd

df = pd.read_csv("dados/diabetes.csv")
idade = df["age"].to_numpy()
print(f"média da população: {idade.mean():.2f}")

rng = np.random.default_rng(seed=1)
for k in range(5):
    a = rng.choice(idade, size=30, replace=False)
    print(f"amostra {k + 1}: média {a.mean():.2f}")
