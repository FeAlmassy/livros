import numpy as np
import pandas as pd
from scipy import stats

bp = pd.read_csv("dados/diabetes.csv")["bp"].to_numpy()
mu, sigma = stats.norm.fit(bp)                   # EMV: média e dp com divisor n
print(f"EMV: mu = {mu:.3f}, sigma = {sigma:.3f}")
print(f"média {bp.mean():.3f}, dp (n) {bp.std(ddof=0):.3f}, "
      f"dp (n - 1) {bp.std(ddof=1):.3f}")
print(f"log-verossimilhança máxima: {stats.norm.logpdf(bp, mu, sigma).sum():.2f}")
