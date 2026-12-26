from fractions import Fraction as F
from math import comb, perm, factorial, prod
assert F(13,52)+F(4,52)-F(1,52)==F(4,13)
assert sum(1 for a in range(1,7) for b in range(1,7) if a+b==7)==6
assert perm(10,3)==720 and comb(10,3)==120 and 720//factorial(3)==120
assert comb(60,6)==50063860 and 960_000<comb(60,6)/52<965_000
assert 8e81<factorial(60)<9e81
p23=1-prod(F(365-i,365) for i in range(23)); assert round(float(p23),4)==0.5073
assert comb(23,2)==253
p50=1-prod(F(365-i,365) for i in range(50)); assert round(float(p50),2)==0.97
print("OK")
