import numpy as np
from scipy import stats

# a tabela do capítulo 4: IMC < 30 / >= 30  x  progressão alta / baixa
tabela = np.array([[142, 201],
                   [79, 20]])
qui2, p, gl, esperado = stats.chi2_contingency(tabela, correction=False)
print("esperado sob independência:\n", esperado.round(1))
print(f"qui² = {qui2:.2f}, g.l. = {gl}, p = {p:.1e}")
