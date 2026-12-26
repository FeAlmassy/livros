import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from sklearn.metrics import confusion_matrix, roc_auc_score, roc_curve
import _estilo

df = pd.read_csv("dados/diabetes.csv")
df["alta"] = (df["target"] > df["target"].median()).astype(int)
p = smf.logit("alta ~ bmi + bp", data=df).fit(disp=0).predict(df)

for corte in (0.5, 0.3):
    vn, fp, fn, vp = confusion_matrix(df["alta"], p >= corte).ravel()
    print(f"corte {corte}: VP {vp}, FP {fp}, FN {fn}, VN {vn}")
    print(f"  acurácia {(vp + vn) / len(df):.3f}, precisão {vp / (vp + fp):.3f}")
    print(f"  revocação {vp / (vp + fn):.3f}")
print(f"AUC = {roc_auc_score(df['alta'], p):.3f}")

fpr, tpr, _ = roc_curve(df["alta"], p)
fig, ax = plt.subplots(figsize=(3.2, 3.0))
ax.plot(fpr, tpr); ax.plot([0, 1], [0, 1], ":", color="gray")
ax.set_xlabel("taxa de falsos positivos")
ax.set_ylabel("taxa de verdadeiros positivos")
ax.set_aspect("equal")
fig.savefig("../figuras/cap20_roc.pdf")
