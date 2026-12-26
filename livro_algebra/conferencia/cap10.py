import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
from fractions import Fraction as F
P = mesc(F(1,5), M([[4,2],[2,1]])); confere("P", mul(P,P), P)
confere("P(2,1)", mul(P, coluna(2,1)), coluna(2,1)); confere("P(-1,2)", mul(P, coluna(-1,2)), coluna(0,0))
H = msoma(mesc(2,P), mesc(-1,I(2))); confere("H", H, mesc(F(1,5), M([[3,4],[4,-3]])))
confere("H(-1,2)", mul(H, coluna(-1,2)), coluna(1,-2)); confere("H2", mul(H,H), I(2))
D = M([[0,1,0],[0,0,2],[0,0,0]]); confere("Dp", mul(D, coluna(3,5,4)), coluna(5,8,0)); confere("D3", pot(D,3), M([[0]*3]*3))
A = M([[2,1],[1,2]]); Pb = M([[1,1],[1,-1]]); confere("diag", mul(inversa(Pb), mul(A,Pb)), M([[3,0],[0,1]]))
confere("coord", mul(inversa(Pb), coluna(3,1)), coluna(2,1))
# exercícios
R = M([[0,-1],[1,0]]); Fx = M([[1,0],[0,-1]]); print("10.3 RF", mul(R,Fx), "FR", mul(Fx,R))
P5 = mesc(F(1,10), M([[1,3],[3,9]])); confere("10.5", mul(P5,P5), P5)
D3 = M([[0,1,0,0],[0,0,2,0],[0,0,0,3],[0,0,0,0]]); confere("10.7", pot(D3,4), M([[0]*4]*4))
T8 = M([[1,1,1],[0,1,2],[0,0,1]]); T8i = M([[1,-1,1],[0,1,-2],[0,0,1]]); confere("10.8", mul(T8,T8i), I(3))
confere("10.9", mul(inversa(M([[1,1],[0,1]])), mul(M([[1,2],[0,3]]), M([[1,1],[0,1]]))), M([[1,0],[0,3]]))
fim()
