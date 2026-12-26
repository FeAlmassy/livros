import pandas as pd

df = pd.read_csv("dados/diabetes.csv")
obeso = df["bmi"] >= 30
alta = df["target"] > df["target"].median()

p_obeso = obeso.mean()
p_ambos = (obeso & alta).mean()
print(f"P(obeso) = {p_obeso:.3f}, P(obeso e alta) = {p_ambos:.3f}")
print(f"P(alta | obeso) = {p_ambos / p_obeso:.3f}")
print(f"conferindo: {alta[obeso].mean():.3f}")   # filtra e calcula

# independência? compare P(obeso | sexo) com P(obeso)
print(obeso.groupby(df["sex"]).mean().round(3).rename("P(obeso | sexo)"))
