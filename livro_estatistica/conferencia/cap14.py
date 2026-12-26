from scipy import stats
import numpy as np
assert round(stats.t.ppf(.975,19),3)==2.093
assert round(2.5758/1.96-1,2)==0.31
assert round(42-2.13*8/4,2)==37.74
assert round((1.96*.5/.03)**2)==1067
assert abs((1-1/442)**442-np.exp(-1))<1e-3
assert 92.41<94.65<103.70
print("OK")
