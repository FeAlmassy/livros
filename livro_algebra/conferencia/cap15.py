import sys, os, math; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
from fractions import Fraction as F
def proj(u):  # u u^T / u.u
    n=sum(x*x for x in u); return [[F(a*b,n) for b in u] for a in u]
def esp(pares): # soma lambda * proj
    n=len(pares[0][1]); S=[[F(0)]*n for _ in range(n)]
    for l,u in pares: S=msoma(S, mesc(l, proj(u)))
    return S
confere("2x2", esp([(3,(1,1)),(1,(1,-1))]), M([[2,1],[1,2]]))
confere("GS plano", sub(v(1,0,-1), esc(F(1,2), v(1,-1,0))), v(F(1,2),F(1,2),-1))
confere("3x3", esp([(4,(1,1,1)),(1,(1,-1,0)),(1,(1,1,-2))]), M([[2,1,1],[1,2,1],[1,1,2]]))
confere("perp", [dot(v(1,1,1),v(1,-1,0)), dot(v(1,1,1),v(1,1,-2)), dot(v(1,-1,0),v(1,1,-2))], [0,0,0])
def charp(A,l): return det(msoma(A, mesc(-l, I(len(A)))))
confere("hip", [charp(M([[1,2],[2,1]]),l) for l in (3,-1)], [0,0])
# x^T A x expandido
for (x,y) in [(1,2),(-3,5),(2,-7)]:
    confere("forma", mul(mul(M([[x,y]]), M([[2,1],[1,2]])), coluna(x,y))[0][0], 2*x*x+2*x*y+2*y*y)
    a,b,c=3,F(5,2),7
    confere("completar", a*(x+b/a*y)**2+(a*c-b*b)/a*y*y, a*x*x+2*b*x*y+c*y*y)
# exercícios
A1=M([[3,4],[4,-3]]); confere("15.1", esp([(5,(2,1)),(-5,(1,-2))]), A1)
confere("15.2", esp([(5,(1,2)),(0,(2,-1))]), M([[1,2],[2,4]]))
for A,esperado in [(M([[2,-1],[-1,2]]),True),(M([[1,2],[2,1]]),False),(M([[1,1],[1,1]]),False),(M([[2,3],[3,5]]),True)]:
    a,b,c=A[0][0],A[0][1],A[1][1]; assert (a>0 and a*c-b*b>0)==esperado
confere("15.5a", [charp(M([[1,F(1,2)],[F(1,2),1]]),l) for l in (F(3,2),F(1,2))], [0,0])
confere("15.5b", [charp(M([[1,3],[3,1]]),l) for l in (4,-2)], [0,0])
A7=M([[5,2],[2,2]]); confere("15.7", mul(A7,coluna(2,1)), coluna(12,6)); confere("15.7b", mul(A7,coluna(1,-2)), coluna(1,-2))
confere("15.9", esp([(2,(1,1)),(4,(1,-1))]), M([[3,-1],[-1,3]]))
fim()
