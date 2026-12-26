from fractions import Fraction as F
from math import comb, exp, factorial
p={s:F(6-abs(s-7),36) for s in range(2,13)}
assert sum(p.values())==1 and sum(x*q for x,q in p.items())==7
assert sum((x-7)**2*q for x,q in p.items())==F(35,6)
assert sum(x*q*36 for x,q in p.items())==252
assert comb(4,2)==6
assert abs((500*0.03*0.97)**0.5-3.8)<0.05
assert round(1/0.03)==33
assert abs(sum(100/i for i in range(1,101))-519)<0.5
assert round(exp(-2),4)==0.1353
print("OK")
