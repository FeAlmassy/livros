from fractions import Fraction as F
from itertools import product
pY={y:F(2*y-1,36) for y in range(1,7)}; assert sum(pY.values())==1
EY=sum(y*p for y,p in pY.items()); assert EY==F(161,36)
assert F(1,6)!=F(11,36)
assert abs(19.52+191.30+2*24.16-259.15)<0.02
assert (9+16)**0.5==5 and (25+144)**0.5==13
# ex. 2: S e D
pares=list(product(range(1,7),repeat=2))
ES=F(sum(a+b for a,b in pares),36); ED=F(sum(a-b for a,b in pares),36)
assert F(sum((a+b)*(a-b) for a,b in pares),36)-ES*ED==0
assert (0.25/1000)**0.5<0.0159
print("OK")
