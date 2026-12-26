# Cores e tamanhos dos gráficos do livro (importado pelos exemplos que desenham).
import locale

import matplotlib as mpl

# vírgula decimal nos eixos, como no texto
locale.setlocale(locale.LC_NUMERIC, "pt_BR.UTF-8")

AZUL, LARANJA, VERDE, VERMELHO = "#2F5F8A", "#B7410E", "#1A7F37", "#C62828"
mpl.rcParams.update({
    "figure.figsize": (6.4, 3.0), "font.size": 9, "axes.spines.top": False,
    "axes.spines.right": False, "axes.prop_cycle": mpl.cycler(color=[AZUL, LARANJA, VERDE]),
    "savefig.bbox": "tight", "pdf.fonttype": 42, "axes.formatter.use_locale": True,
})
