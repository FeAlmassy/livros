# Grava em figuras/dados/ os CSVs que os gráficos (pgfplots) leem. Roda depois de dados.py.
import numpy as np
import pandas as pd

df = pd.read_csv("dados/diabetes.csv")
fig = "../figuras/dados/"

# cap. 1: frequência por classe de idade
f = pd.cut(df["age"], bins=range(10, 90, 10), right=False).value_counts().sort_index()
# (o histograma do pgfplots precisa de uma linha final que só marca onde a última barra termina)
def hist(ini, freq, arquivo):
    pd.DataFrame({"ini": list(ini), "freq": list(freq)}).to_csv(fig + arquivo, index=False)
hist(range(10, 90, 10), list(f.to_numpy()) + [0], "cap01_idades.csv")

# cap. 2: histograma da progressão (target), classes de 25
t = df["target"]
f = pd.cut(t, bins=range(25, 375, 25), right=False).value_counts().sort_index()
hist(range(25, 375, 25), list(f.to_numpy()) + [0], "cap02_target.csv")

# cap. 2: boxplot do IMC (bmi)
x = df["bmi"].to_numpy()
q1, q2, q3 = np.quantile(x, [0.25, 0.5, 0.75])
iqr = q3 - q1
dentro = x[(x >= q1 - 1.5 * iqr) & (x <= q3 + 1.5 * iqr)]
fora = np.sort(x[(x < q1 - 1.5 * iqr) | (x > q3 + 1.5 * iqr)])
with open(fig + "cap02_boxplot.tex", "w") as arq:
    arq.write(f"\\def\\bxqum{{{q1:.2f}}}\\def\\bxmed{{{q2:.2f}}}\\def\\bxqtres{{{q3:.2f}}}"
              f"\\def\\bxmin{{{dentro.min():.2f}}}\\def\\bxmax{{{dentro.max():.2f}}}"
              f"\\def\\bxcercasup{{{q3 + 1.5 * iqr:.2f}}}\\def\\bxfora{{{','.join(f'{v:.1f}' for v in fora)}}}\n")
pd.DataFrame({"bmi": x}).to_csv(fig + "cap02_bmi.csv", index=False)

# cap. 4: galeria de correlações (dados simulados, semente fixa)
rng = np.random.default_rng(seed=10)
paineis = {}
for i, r in enumerate([-0.9, -0.5, 0.0, 0.5, 0.9]):
    z = rng.multivariate_normal([0, 0], [[1, r], [r, 1]], size=80)
    paineis[f"p{i}"] = z
u = rng.uniform(-2, 2, size=80)
paineis["p5"] = np.c_[u, u**2 + rng.normal(0, 0.25, size=80)]
with open(fig + "cap04_galeria.tex", "w") as arq:
    for k, z in paineis.items():
        np.savetxt(fig + f"cap04_{k}.csv", z, delimiter=",", header="x,y", comments="", fmt="%.4f")
        arq.write(f"\\expandafter\\def\\csname rgal{k}\\endcsname{{{f'{np.corrcoef(z.T)[0, 1]:.2f}'.replace('.', '{,}')}}}\n")

# cap. 10: binomial(100, 0,5)
from scipy import stats as _st
_k = np.arange(30, 71)
np.savetxt(fig + "cap10_binom.csv", np.c_[_k, _st.binom.pmf(_k, 100, 0.5)],
           delimiter=",", header="k,p", comments="", fmt=["%d", "%.6f"])
