import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
from fractions import Fraction as F
def mq(A,b): return mul(inversa(mul(T(A),A)), mul(T(A),coluna(*b)))
A = M([[1,0],[1,1],[1,2]]); confere("reta3", mq(A,(6,0,0)), coluna(5,-3))
t = [-2,-1,0,1,2]; b = (4,2,1,1,2)
Ar = M([[1,x] for x in t]); xr = mq(Ar,b); confere("reta5", xr, coluna(2,F(-1,2)))
p = mul(Ar,xr); e = [b[i]-p[i][0] for i in range(5)]; confere("erros", e, [1,F(-1,2),-1,F(-1,2),1]); confere("sq", sum(x*x for x in e), F(7,2))
Ap = M([[1,x,x*x] for x in t]); confere("ATA", mul(T(Ap),Ap), M([[5,0,10],[0,10,0],[10,0,34]])); confere("ATb", mul(T(Ap),coluna(*b)), coluna(10,-5,27))
confere("parab", mq(Ap,b), coluna(1,F(-1,2),F(1,2))); confere("exata", mul(Ap, mq(Ap,b)), coluna(*b))
Aq = M([[1,3],[2,3],[2,0]]); confere("QR ex", mq(Aq,(3,0,3)), coluna(1,0)); confere("ATA q", mul(T(Aq),Aq), M([[9,9],[9,18]]))
# exercícios
x2 = mq(A,(0,1,3)); confere("12.2", x2, coluna(F(-1,6),F(3,2))); p2=mul(A,x2); print("12.2 erros", [ (0,1,3)[i]-p2[i][0] for i in range(3)])
confere("12.3", mq(M([[1],[2],[3]]),(2,3,5)), coluna(F(23,14)))
confere("12.4", mq(M([[1,1],[1,-1],[1,2]]),(2,0,4)), coluna(F(8,7),F(9,7)))
confere("12.5", mq(M([[1,0,0],[1,1,0],[1,0,1],[1,1,1]]),(1,2,2,4)), coluna(F(3,4),F(3,2),F(3,2)))
confere("12.6", mq(Aq,(1,1,1)), coluna(F(4,9),F(1,9)))
confere("12.9", mq(M([[1,-1],[1,0],[1,1]]),(1,2,6)), coluna(3,F(5,2)))
fim()
