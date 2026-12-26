# Grava em codigo/dados/ os conjuntos de dados que os exemplos leem (roda antes de todos).
import numpy as np
import pandas as pd
from sklearn.datasets import load_diabetes

df = load_diabetes(as_frame=True, scaled=False).frame
df[["age", "sex", "bmi", "bp", "target"]].to_csv("dados/diabetes.csv", index=False)

# cap. 16: um teste A/B simulado (conversão 10% no controle, 11% no tratamento)
_rng = np.random.default_rng(seed=31)
_n = 20_000
_grupo = _rng.integers(0, 2, size=_n)                  # 0 = A, 1 = B
_conv = _rng.random(_n) < np.where(_grupo == 1, 0.11, 0.10)
pd.DataFrame({"grupo": _grupo, "converteu": _conv.astype(int)}).to_csv(
    "dados/ab.csv", index=False)

# caps. 19 e 21: o conjunto de diabetes com as dez variáveis
df.to_csv("dados/diabetes_completo.csv", index=False)
