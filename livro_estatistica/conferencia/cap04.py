from fractions import Fraction as F
import math
x=[1,2,3,4,5]; y=[2,4,5,4,5]
mx=F(sum(x),5); my=F(sum(y),5); assert (mx,my)==(3,4)
dx=[a-mx for a in x]; dy=[b-my for b in y]
assert dx==[-2,-1,0,1,2] and dy==[-2,0,1,0,1]
p=[a*b for a,b in zip(dx,dy)]; assert p==[4,0,0,0,2] and sum(p)==6
cov=F(6,4); sx2=F(sum(a*a for a in dx),4); sy2=F(sum(b*b for b in dy),4)
assert cov==F(3,2) and sx2==F(5,2) and sy2==F(3,2)
r=float(cov)/math.sqrt(sx2*sy2); assert abs(r-0.7746)<1e-4
# Simpson
assert round(81/87,3)==0.931 and round(192/263,3)==0.730 and round(234/270,3)==0.867 and round(55/80,3)==0.688
assert 81+192==273 and 234+55==289 and 87+263==350 and 270+80==350
assert round(273/350,3)==0.780 and round(289/350,3)==0.826
assert 142+201==343 and 79+20==99
print("OK")
