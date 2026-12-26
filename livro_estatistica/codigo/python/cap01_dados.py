import pandas as pd
from sklearn.datasets import load_diabetes

# 442 pacientes; scaled=False mantém as unidades originais
df = load_diabetes(as_frame=True, scaled=False).frame
df = df[["age", "sex", "bmi", "bp", "target"]]
df.to_csv("dados/diabetes.csv", index=False)  # para o Rust

print(df.shape)          # (linhas, colunas)
print(df.head(4))        # as 4 primeiras linhas
print(df["sex"].value_counts())
