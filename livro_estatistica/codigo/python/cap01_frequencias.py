import pandas as pd

df = pd.read_csv("dados/diabetes.csv")
# classes de 10 anos: [10, 20), [20, 30), ..., [70, 80)
classes = pd.cut(df["age"], bins=range(10, 90, 10), right=False)
tab = classes.value_counts().sort_index().to_frame("freq")
tab["rel"] = (tab["freq"] / len(df)).round(3)
tab["acum"] = tab["freq"].cumsum()
print(tab)
