from scipy import stats
import numpy as np
assert round(stats.chisquare([10043,9957]).pvalue,3)==0.543
assert round(1-.95**20,2)==0.64
pa,pb=200/4000,240/4000; pc=440/8000
z=(pb-pa)/np.sqrt(pc*(1-pc)*2/4000); assert round(z,2)==1.96
assert round(stats.chisquare([50600,49400]).pvalue,4)<0.0002
print("OK")
