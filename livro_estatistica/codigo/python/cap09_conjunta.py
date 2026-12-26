from fractions import Fraction
from itertools import product
import pandas as pd

# X = primeiro dado, Y = maior dos dois dados
linhas = [(d1, max(d1, d2)) for d1, d2 in product(range(1, 7), repeat=2)]
df = pd.DataFrame(linhas, columns=["X", "Y"])
conj = pd.crosstab(df["X"], df["Y"])            # contagens: divida por 36
print(conj)
print("marginal de Y (x 36):", conj.sum(axis=0).tolist())

# P(Y = 6 | X = 2) = P(X = 2, Y = 6) / P(X = 2)
print("P(Y = 6 | X = 2) =", Fraction(int(conj.loc[2, 6]), int(conj.loc[2].sum())))
print("P(Y = 6) =", Fraction(int(conj[6].sum()), 36))
