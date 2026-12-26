import numpy as np

rng = np.random.default_rng(seed=24)
n, reps = 25, 100_000
mundos = {
    "normal": rng.standard_normal((reps, n)),
    "t com 3 g.l.": rng.standard_t(3, (reps, n)),   # caudas pesadas
}
for nome, x in mundos.items():          # centro verdadeiro: 0 nos dois
    media, mediana = x.mean(axis=1), np.median(x, axis=1)
    print(f"{nome:>13}: EQM da média {np.mean(media**2):.4f}, "
          f"da mediana {np.mean(mediana**2):.4f}")
