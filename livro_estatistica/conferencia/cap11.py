import numpy as np
p=np.pi/4
assert round(4*1.96*np.sqrt(p*(1-p)/100),2)==0.32      # ~0,34 com p estimado
assert round(4*1.96*np.sqrt(p*(1-p)/1e6),4)==0.0032
lam,mu=0.5,1/1.6; rho=lam/mu; assert round(rho/(mu-lam),1)==6.4
assert round(100*sum(1/k for k in range(1,101)))==519
print("OK")
