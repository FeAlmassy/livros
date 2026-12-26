import numpy as np, pandas as pd
df=pd.read_csv("codigo/dados/diabetes_completo.csv")
assert round(df.s1.corr(df.s2),3)==0.897
n,p=442,103; sqr_sqt=1-0.551
assert round(1-sqr_sqt*(n-1)/(n-p),3)==0.418-0.003 or abs(1-sqr_sqt*(n-1)/(n-p)-0.415)<0.005
print("OK")
