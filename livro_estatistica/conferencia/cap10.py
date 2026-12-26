from scipy import stats
import numpy as np
assert round(stats.binom(100,.5).cdf(45),4)==0.1841==round(stats.norm(50,5).cdf(45.5),4)
assert round(stats.norm(50,5).cdf(45),4)==0.1587
assert round(1.96*np.sqrt(.25/1000),3)==0.031
assert round(stats.gamma(30,scale=1/30).cdf(1+1.96/np.sqrt(30)),3)==0.966
assert 35/12/(0.01*0.05) > 5000   # ex. 2: n de Chebyshev
print("OK")
