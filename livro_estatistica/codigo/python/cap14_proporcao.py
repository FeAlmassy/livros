from statsmodels.stats.proportion import proportion_confint

# 520 de 1000 entrevistados; e um caso pequeno: 2 de 20
for k, n in [(520, 1000), (2, 20)]:
    for metodo in ["normal", "wilson"]:
        a, b = proportion_confint(k, n, alpha=0.05, method=metodo)
        print(f"{k:>3}/{n:<4} {metodo:>6}: [{a:.4f}, {b:.4f}]")
