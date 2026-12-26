import pandas as pd

# cálculos renais: sucesso de dois tratamentos (Charig et al., 1986)
d = pd.DataFrame({
    "tratamento": ["A", "A", "B", "B"],
    "pedra": ["pequena", "grande", "pequena", "grande"],
    "sucessos": [81, 192, 234, 55],
    "pacientes": [87, 263, 270, 80],
})
d["taxa"] = (d["sucessos"] / d["pacientes"]).round(3)
print(d.pivot(index="pedra", columns="tratamento", values="taxa"))

total = d.groupby("tratamento")[["sucessos", "pacientes"]].sum()
print((total["sucessos"] / total["pacientes"]).round(3))
