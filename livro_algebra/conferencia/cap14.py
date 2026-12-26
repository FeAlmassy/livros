import sys, os, math; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
from fractions import Fraction as F
A=M([[4,1],[2,3]]); X=M([[1,1],[1,-2]]); L=M([[5,0],[0,2]])
confere("Xinv", inversa(X), mesc(F(1,3), M([[2,1],[1,-1]]))); confere("XLX", mul(X,mul(L,inversa(X))), A)
for k in range(1,7):
    confere(f"A^{k}", pot(A,k), mesc(F(1,3), M([[2*5**k+2**k, 5**k-2**k],[2*5**k-2*2**k, 5**k+2*2**k]])))
confere("A3", pot(A,3), M([[86,39],[78,47]]))
fib=[0,1]
for _ in range(40): fib.append(fib[-1]+fib[-2])
phi=(1+5**.5)/2; psi=(1-5**.5)/2
assert all(round((phi**k-psi**k)/5**.5)==fib[k] for k in range(40)); print("phi^10/sqrt5", phi**10/5**.5)
Fm=M([[1,1],[1,0]]); confere("Fib matriz", mul(pot(Fm,10), coluna(1,0)), coluna(89,55))
Mk=M([[F(8,10),F(3,10)],[F(2,10),F(7,10)]]); u=coluna(1,0)
vals=[]
for k in range(9):
    esper=[F(3,5)+F(2,5)*F(1,2)**k, F(2,5)-F(2,5)*F(1,2)**k]; confere(f"markov {k}", [u[0][0],u[1][0]], esper); vals.append(float(u[0][0])); u=mul(Mk,u)
print(vals)
# exercícios
A1=M([[1,2],[2,1]]); X1=M([[1,1],[1,-1]]); confere("14.1", mul(X1,mul(M([[3,0],[0,-1]]),inversa(X1))), A1)
for k in range(1,6): confere(f"14.2 {k}", pot(A1,k), mesc(F(1,2), M([[3**k+(-1)**k, 3**k-(-1)**k],[3**k-(-1)**k, 3**k+(-1)**k]])))
B=M([[2,1,1],[1,2,1],[1,1,2]]); XB=T(M([[1,1,1],[1,-1,0],[1,0,-1]])); confere("14.4", mul(XB, mul(M([[4,0,0],[0,1,0],[0,0,1]]), inversa(XB))), B)
luc=[2,1]
for _ in range(30): luc.append(luc[-1]+luc[-2])
assert all(round(phi**k+psi**k)==luc[k] for k in range(30))
g=[0,1]
for _ in range(20): g.append(g[-1]+2*g[-2])
assert all(g[k]==(2**k-(-1)**k)//3 for k in range(20))
X8=M([[1,1],[0,1]]); confere("14.8", mul(X8,mul(M([[1,0],[0,2]]),inversa(X8))), M([[1,1],[0,2]]))
M9=M([[F(9,10),F(2,10)],[F(1,10),F(8,10)]]); confere("14.9", mul(M9,coluna(2,1)), coluna(2,1)); confere("14.9b", det(msoma(M9,mesc(F(-7,10),I(2)))), 0)
fim()
