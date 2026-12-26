from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

# detectar 10% -> 11% (lift de 10%) com alfa 5% e poder 80%
for base, novo in [(0.10, 0.11), (0.10, 0.105), (0.02, 0.022)]:
    h = proportion_effectsize(novo, base)       # efeito padronizado de Cohen
    n = NormalIndPower().solve_power(h, power=0.8, alpha=0.05)
    print(f"{base:.1%} -> {novo:.1%}: {n:>8,.0f} por grupo")
