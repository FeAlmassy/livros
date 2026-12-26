import numpy as np
import pandas as pd

x = pd.read_csv("dados/diabetes.csv")["bmi"].to_numpy()

print(f"amplitude:  {x.max() - x.min():.2f}")
print(f"variância:  {x.var(ddof=1):.3f}")
print(f"desvio:     {x.std(ddof=1):.3f}")
print(f"coef. var.: {x.std(ddof=1) / x.mean():.3f}")
q1, q2, q3 = np.quantile(x, [0.25, 0.5, 0.75])
print(f"quartis:    {q1:.2f} {q2:.2f} {q3:.2f}")
print(f"IQR:        {q3 - q1:.2f}")
