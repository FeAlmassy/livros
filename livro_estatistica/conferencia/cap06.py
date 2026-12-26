from fractions import Fraction as F
assert (F(1,6))/(F(3,6))==F(1,3)
assert F(4,52)*F(3,51)==F(1,221) and round(1/221,4)==0.0045
assert round((5/6)**4,3)==0.482 and round(1-(5/6)**4,3)==0.518
pp=0.99*0.01+0.05*0.99; assert round(pp,4)==0.0594 and round(0.0099/pp,3)==0.167
p1=0.0099/pp; p2=0.99*p1/(0.99*p1+0.05*(1-p1)); assert 0.79<p2<0.81
assert round(0.05*990)==50 or 0.05*990==49.5
print("OK")
