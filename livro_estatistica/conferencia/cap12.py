import numpy as np
assert round(4*4/5,1)==3.2
assert abs(0.8**2+0.8**2*8-5.76)<1e-9 and 2*16/4==8      # EQM divisor n e n-1
mu,s,n=2,4,10; c=mu**2/(mu**2+s**2/n); assert round(c,2)==0.71
assert round((c-1)**2*mu**2+c**2*s**2/n,3)==1.143
assert round(np.sqrt(.52*.48/1000),4)==0.0158
assert round(np.sqrt((442-40)/441),3)==0.955
print("OK")
