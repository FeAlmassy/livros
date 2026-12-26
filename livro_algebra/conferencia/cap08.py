import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
confere("dep", soma(esc(2,v(4,5,6)), esc(-1,v(1,2,3))), v(7,8,9))
confere("indep det", det(M([[1,0,1],[0,1,1],[1,1,0]])), -2)
confere("coord", soma(esc(2,v(1,1)), v(1,-1)), v(3,1))
A = M([[1,3,1,2],[2,6,4,8],[0,0,2,4]]); R, piv = rref(A); confere("piv", piv, [0,2])
confere("rel", ([3*x for x in (1,2,0)], [2*x for x in (1,4,2)]), ([3,6,0],[2,8,4]))
# exercícios
for nome, vs in (("a",[[1,2],[3,6]]),("b",[[1,1,0],[0,1,1],[1,0,-1]]),("c",[[1,2,0],[0,1,2],[2,0,1]]),("d",[[1,2,3,4],[2,3,4,5],[3,4,5,6]])):
    R, piv = rref(T(M(vs))); print("8.1", nome, "posto", len(piv), "de", len(vs))
R, piv = rref(M([[1,1,0],[1,-1,0],[0,0,1]])) ; print("8.3 base?", len(piv))
c = mul(inversa(M([[1,1,0],[1,-1,0],[0,0,1]])), coluna(3,1,2)); print("8.3 coord", c)
print("8.6", det(M([[1,1,0],[0,1,1],[0,0,1]])))
A7 = M([[1,2,0,1],[2,4,1,4],[3,6,1,5]]); print("8.7", rref(A7))
confere("8.7 s1", mul(A7, coluna(-2,1,0,0)), coluna(0,0,0)); confere("8.7 s2", mul(A7, coluna(-1,0,-2,1)), coluna(0,0,0))
R, piv = rref(T(M([[1,0,1,0],[0,1,0,1],[1,1,1,1],[1,0,0,0]]))); print("8.9 dim", len(piv))
fim()
