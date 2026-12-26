from scipy import stats
import numpy as np
assert [round(stats.binom.pmf(7,10,q),4) for q in (.5,.7,.9)]==[0.1172,0.2668,0.0574]
assert round(-1787.77/np.log(10))==-776
assert round(stats.binom.pmf(7,10,.7)/stats.binom.pmf(7,10,.5),2)>2
assert round(3/np.sqrt(50),3)==0.424 and (3/0.1)**2==900
print("OK")
