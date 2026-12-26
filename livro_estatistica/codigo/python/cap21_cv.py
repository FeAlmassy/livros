import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import PredefinedSplit, cross_val_score

df = pd.read_csv("dados/diabetes_completo.csv")
y = df["target"]
dobra = np.arange(len(df)) % 5                 # paciente i vai para a dobra i mod 5
cv = PredefinedSplit(dobra)
for nome, cols in [("IMC", ["bmi"]), ("IMC + pressão", ["bmi", "bp"]),
                   ("todas as 10", list(df.columns[:-1]))]:
    eqm = -cross_val_score(LinearRegression(), df[cols], y, cv=cv,
                           scoring="neg_mean_squared_error")
    print(f"{nome}: EQM médio {eqm.mean():.0f}")
    print("  por dobra:", " ".join(f"{e:.0f}" for e in eqm))
