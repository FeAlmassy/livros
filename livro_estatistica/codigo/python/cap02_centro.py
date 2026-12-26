import pandas as pd
from scipy import stats

df = pd.read_csv("dados/diabetes.csv")
y = df["target"]          # progressão da doença

print(f"média:          {y.mean():.2f}")
print(f"mediana:        {y.median():.2f}")
print(f"moda:           {y.mode().tolist()}")
print(f"média aparada:  {stats.trim_mean(y, 0.1):.2f}")
