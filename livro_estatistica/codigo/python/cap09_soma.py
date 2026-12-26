import pandas as pd

df = pd.read_csv("dados/diabetes.csv")
x, y = df["bmi"], df["bp"]
print(f"Var(X) = {x.var():.2f}, Var(Y) = {y.var():.2f}, "
      f"Cov(X, Y) = {x.cov(y):.2f}")
print(f"Var(X + Y) direto:   {(x + y).var():.2f}")
print(f"Var + Var + 2 Cov:   {x.var() + y.var() + 2 * x.cov(y):.2f}")
print(f"só Var + Var:        {x.var() + y.var():.2f}")
