import numpy as np
import pandas as pd

x = pd.read_csv("dados/diabetes.csv")["bmi"].to_numpy()
z = (x - x.mean()) / x.std(ddof=1)     # escores z

print(f"média de z: {z.mean():.3f}, desvio de z: {z.std(ddof=1):.3f}")
for k in [1, 2, 3]:
    dentro = np.mean(np.abs(z) < k)    # fração com |z| < k
    print(f"|z| < {k}: {dentro:.3f}   Chebyshev: >= {1 - 1/k**2:.3f}")
