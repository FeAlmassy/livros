import matplotlib.pyplot as plt
import statsmodels.api as sm
import _estilo

# vazão anual do rio Nilo em Assuã, 1871-1970 (vem com o statsmodels)
nilo = sm.datasets.nile.load_pandas().data.set_index("year")["volume"]
movel = nilo.rolling(window=10).mean()      # média dos últimos 10 anos

fig, ax = plt.subplots(figsize=(6.4, 2.6))
ax.plot(nilo, linewidth=1, label="anual")
ax.plot(movel, linewidth=2, label="média móvel de 10 anos")
ax.set_ylabel("vazão ($10^8$ m³)"); ax.legend(frameon=False)
fig.savefig("../figuras/cap03_nilo.pdf")
nilo.to_csv("dados/nilo.csv")

print(f"1871-1898: média {nilo.loc[:1898].mean():.0f}")
print(f"1899-1970: média {nilo.loc[1899:].mean():.0f}")
