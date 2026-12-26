import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
from fractions import Fraction as F
def auto(A, lam, x): confere(f"auto {lam} {x}", mul(A, coluna(*x)), mesc(lam, coluna(*x)))
def charp(A, lam): return det(msoma(A, mesc(-lam, I(len(A)))))
A=M([[4,1],[2,3]]); auto(A,5,(1,1)); auto(A,2,(1,-2)); confere("p", [charp(A,l) for l in (2,5)], [0,0])
B=M([[2,1,1],[1,2,1],[1,1,2]]); auto(B,4,(1,1,1)); auto(B,1,(1,-1,0)); auto(B,1,(1,0,-1))
for l in range(-3,7): confere(f"p3 {l}", charp(B,l), (1-l)**2*(4-l))
# Leibniz: coef em 3x3 genérica — conferir tr/det numa matriz aleatória
C=M([[1,2,3],[4,5,6],[7,8,10]])
# p(l) = -l^3 + tr l^2 - c1 l + det ; testar via interpolação de 4 valores
vals=[charp(C,l) for l in range(4)]
confere("const", vals[0], det(C))
# coeficiente de l^2: usar diferenças: p(l)=-l^3+a l^2+b l+c
c=vals[0]; s1=vals[1]-c+1; s2=vals[2]-c+8  # a+b, 4a+2b
a=(s2-2*s1)/2; confere("tr", a, tr(C))
# exercícios
A1=M([[1,2],[2,1]]); auto(A1,3,(1,1)); auto(A1,-1,(1,-1))
A2=M([[5,-2],[6,-2]]); auto(A2,1,(1,2)); auto(A2,2,(2,3))
A3=M([[1,2,3],[0,4,5],[0,0,6]]); auto(A3,1,(1,0,0)); auto(A3,4,(2,3,0)); auto(A3,6,(16,25,10))
A7=M([[6,-1],[2,3]]); confere("13.7", [charp(A7,4),charp(A7,5)], [0,0])
A8=M([[2,1],[1,2]]); confere("13.8", mul(pot(A8,10), coluna(1,0)), coluna(29525,29524))
A9=M([[F(8,10),F(3,10)],[F(2,10),F(7,10)]]); auto(A9,1,(3,2)); confere("13.9 half", charp(A9,F(1,2)), 0)
fim()
