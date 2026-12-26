from math import exp, erf, sqrt
Phi=lambda z:0.5*(1+erf(z/sqrt(2)))
assert round(Phi(180/7-170/7)-Phi(160/7-170/7),2)==0.85
assert round(1-Phi(15/7),3)==0.016 and round(15/7,2)==2.14
assert round(exp(-1.5),4)==0.2231
assert round(1-Phi(2),3)==0.023  # ex. 8: 184 ~ 2 dp
print("OK")
