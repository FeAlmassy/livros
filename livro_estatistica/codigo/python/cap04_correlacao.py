import numpy as np
import pandas as pd

df = pd.read_csv("dados/diabetes.csv")
x, y = df["bmi"], df["target"]

print(f"covariância: {x.cov(y):.2f}")      # divide por n - 1
print(f"correlação:  {x.corr(y):.4f}")     # Pearson
print(np.corrcoef(x, y).round(4))          # a matriz 2 x 2
