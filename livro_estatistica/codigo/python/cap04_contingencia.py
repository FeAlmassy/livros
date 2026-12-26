import pandas as pd

df = pd.read_csv("dados/diabetes.csv")
obeso = (df["bmi"] >= 30).map({True: "IMC >= 30", False: "IMC < 30"})
alta = (df["target"] > df["target"].median()).map(
    {True: "alta", False: "baixa"})

print(pd.crosstab(obeso, alta, margins=True, margins_name="total"))
# frequências relativas dentro de cada linha
print(pd.crosstab(obeso, alta, normalize="index").round(3))
