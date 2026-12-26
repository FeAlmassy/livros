import numpy as np

# Uma loja com um caixa. Clientes chegam a cada Exp(média 2 min) e são
# atendidos em Exp(média 1,6 min). Quanto tempo se espera na fila?
rng = np.random.default_rng(seed=21)

def espera_media(n_clientes):
    chegadas = rng.exponential(2.0, n_clientes).cumsum()
    servico = rng.exponential(1.6, n_clientes)
    livre, esperas = 0.0, np.empty(n_clientes)
    for i in range(n_clientes):
        inicio = max(chegadas[i], livre)      # espera o caixa liberar
        esperas[i] = inicio - chegadas[i]
        livre = inicio + servico[i]
    return esperas.mean()

dias = np.array([espera_media(200) for _ in range(2000)])
ep = dias.std(ddof=1) / np.sqrt(len(dias))
print(f"espera média: {dias.mean():.2f} min  (erro padrão {ep:.2f})")
print(f"dias com espera média acima de 10 min: {np.mean(dias > 10):.3f}")
