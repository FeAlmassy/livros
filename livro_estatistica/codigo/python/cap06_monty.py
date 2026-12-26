import numpy as np

rng = np.random.default_rng(seed=9)
n = 100_000
premio = rng.integers(0, 3, size=n)     # porta do carro
escolha = rng.integers(0, 3, size=n)    # primeira escolha

# quem fica ganha se acertou de primeira;
# quem troca ganha exatamente quando errou de primeira
fica = np.mean(escolha == premio)
troca = np.mean(escolha != premio)
print(f"ficar: {fica:.4f}   trocar: {troca:.4f}")
