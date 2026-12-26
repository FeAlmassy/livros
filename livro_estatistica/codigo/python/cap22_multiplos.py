import numpy as np
from scipy import stats
from statsmodels.stats.multitest import multipletests

# 1000 testes: 900 hipóteses nulas verdadeiras e 100 efeitos reais
rng = np.random.default_rng(seed=38)
efeito = np.r_[np.zeros(900), np.full(100, 0.5)]
a = rng.normal(0, 1, (1000, 50))
b = rng.normal(efeito[:, None], 1, (1000, 50))
p = stats.ttest_ind(a, b, axis=1).pvalue
np.savetxt("dados/cap22_pvalores.csv", p, header="p", comments="")

real = efeito > 0
for nome, rejeita in [("sem correção", p < 0.05),
                      ("Bonferroni", multipletests(p, 0.05, "bonferroni")[0]),
                      ("BH (FDR 5%)", multipletests(p, 0.05, "fdr_bh")[0])]:
    vp, fp = (rejeita & real).sum(), (rejeita & ~real).sum()
    print(f"{nome}: {vp} reais, {fp} falsos")
    print(f"  fração de falsas descobertas {fp / max(vp + fp, 1):.2f}")
