# Contas à mão do capítulo 2, com frações exatas.
from fractions import Fraction as F
import numpy as np
t=[3,5,2,8,4,30,6]
assert sum(t)==58 and F(58,7)==F(sum(t),len(t)); assert sorted(t)[3]==5
u=[2,3,4,5,6,8]; assert F(sum(u),6)==F(14,3); assert (u[2]+u[3])/2==4.5
d=[2,4,4,5,10]; m=F(sum(d),5); assert m==5
dev=[x-m for x in d]; assert dev==[-3,-1,-1,0,5] and sum(dev)==0
assert sum(x*x for x in dev)==36 and F(36,4)==9
assert sum(x*x for x in d)==161 and F(161-5*25,4)==9
q=np.quantile(sorted(t),[.25,.5,.75]); assert list(q)==[3.5,5,7]
assert 7+1.5*3.5==12.25 and 3.5-1.5*3.5==-1.75
# notas do exemplo de padronização
assert (8-6)/2==1 and (75-60)/10==1.5
# Chebyshev: k=2 -> 3/4
assert 1-F(1,4)==F(3,4)
# frequências do capítulo 1 (exemplo do tipo sanguíneo)
s="O A O B A O O AB A O A O B O A O A B O A".split()
assert [s.count(x) for x in ["O","A","B","AB"]]==[9,7,3,1]
assert 97+125+90==312 and round(.219+.283+.204,3)==0.706
print("OK")
