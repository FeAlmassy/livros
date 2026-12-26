import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import _estilo

k, n = 7, 10                                   # 7 caras em 10
p = np.linspace(0, 1, 401)
fig, eixos = plt.subplots(1, 2, figsize=(6.4, 2.4), sharey=True)
for ax, (a, b), titulo in zip(eixos, [(1, 1), (20, 20)],
                              ["priori plana", "priori: moeda quase honesta"]):
    post = stats.beta(a + k, b + n - k)        # conjugação Beta-binomial
    ax.plot(p, stats.beta(a, b).pdf(p), "--", label="priori")
    ax.plot(p, post.pdf(p), label="posteriori")
    ax.set_title(titulo); ax.set_xlabel("p")
    lo, hi = post.interval(0.95)
    print(f"priori ({a},{b}): média {post.mean():.3f}, "
          f"IC [{lo:.3f}, {hi:.3f}]")
eixos[0].legend(frameon=False)
fig.savefig("../figuras/cap17_beta.pdf")
