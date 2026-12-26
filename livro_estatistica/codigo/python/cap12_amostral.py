import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import _estilo

# Fingimos que os 442 pacientes são a população inteira.
pop = pd.read_csv("dados/diabetes.csv")["target"].to_numpy()
mu, sigma = pop.mean(), pop.std()           # parâmetros (divisor N)
print(f"população: mu = {mu:.2f}, sigma = {sigma:.2f}")

rng = np.random.default_rng(seed=22)
fig, eixos = plt.subplots(1, 2, figsize=(6.4, 2.4))
eixos[0].hist(pop, bins=30); eixos[0].set_title("população")
for n in [10, 40]:
    medias = np.array([rng.choice(pop, n, replace=False).mean()
                       for _ in range(10_000)])
    print(f"n = {n}: média {medias.mean():.2f}, dp {medias.std():.2f}"
          f"  (σ/√n = {sigma / np.sqrt(n):.2f})")
    eixos[1].hist(medias, bins=60, density=True, histtype="step",
                  linewidth=1.2, label=f"n = {n}")
eixos[1].set_title("médias de amostras"); eixos[1].legend(frameon=False)
fig.savefig("../figuras/cap12_amostral.pdf")
