from scipy import stats

Z = stats.norm()                          # normal padrão: média 0, dp 1
for k in [1, 2, 3]:
    print(f"P(|Z| < {k}) = {Z.cdf(k) - Z.cdf(-k):.4f}")
print(f"z tal que P(Z < z) = 0,975: {Z.ppf(0.975):.4f}")

X = stats.norm(loc=170, scale=7)          # alturas: média 170, dp 7
print(f"P(X > 185) = {X.sf(185):.4f}")
print(f"P(160 < X < 180) = {X.cdf(180) - X.cdf(160):.4f}")
print(f"percentil 90: {X.ppf(0.90):.1f} cm")
