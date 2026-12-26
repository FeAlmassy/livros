import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
from fractions import Fraction as F
def penrose(A,X,nome):
    AX=mul(A,X); XA=mul(X,A)
    confere(nome+" P1", mul(AX,A), A); confere(nome+" P2", mul(XA,X), X)
    confere(nome+" P3", T(AX), AX); confere(nome+" P4", T(XA), XA)
A=M([[1,1],[1,1]]); X=mesc(F(1,4),A); penrose(A,X,"posto1"); confere("x+", mul(X,coluna(2,0)), coluna(F(1,2),F(1,2)))
B=M([[1,0,1],[0,1,1]]); XB=mul(T(B), inversa(mul(B,T(B)))); confere("larga", XB, mesc(F(1,3), M([[2,-1],[-1,2],[1,1]])))
penrose(B,XB,"larga"); confere("min", mul(XB,coluna(3,3)), coluna(1,1,2))
C=M([[1,0],[1,1],[1,2]]); XC=mul(inversa(mul(T(C),C)),T(C)); confere("alta", XC, mesc(F(1,6), M([[5,2,-1],[-3,0,3]])))
penrose(C,XC,"alta"); confere("reta", mul(XC,coluna(6,0,0)), coluna(5,-3))
# exercícios
D=M([[3,0,0],[0,0,0],[0,0,-2]]); penrose(D, M([[F(1,3),0,0],[0,0,0],[0,0,F(-1,2)]]), "17.1")
E=M([[1,2],[2,4]]); penrose(E, mesc(F(1,25),E), "17.2")
a=M([[1],[2],[2]]); penrose(a, mesc(F(1,9),T(a)), "17.3")
l=M([[1,1,1]]); penrose(l, mesc(F(1,3),T(l)), "17.4"); confere("17.5", mul(mesc(F(1,3),T(l)), coluna(6)), coluna(2,2,2))
Aa=M([[1,1]]); Bb=M([[1],[0]]); confere("17.10 AB", mul(Aa,Bb), M([[1]]))
penrose(Aa, mesc(F(1,2),T(Aa)), "A+"); penrose(Bb, T(Bb), "B+")
confere("17.10 B+A+", mul(T(Bb), mesc(F(1,2),T(Aa))), M([[F(1,2)]]))
fim()
