import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
A = M([[1,3,1,2],[2,6,4,8],[0,0,2,4]])
confere("nuc AT", mul(M([[2,-1,1]]), A), M([[0,0,0,0]]))
confere("perp", [dot(v(2,-1,1),v(1,2,0)), dot(v(2,-1,1),v(1,4,2)), dot(v(1,3,0,0),v(0,0,-2,1)), dot(v(0,0,1,2),v(-3,1,0,0))], [0,0,0,0])
confere("CR", mul(M([[1,1],[2,4],[0,2]]), M([[1,3,0,0],[0,0,1,2]])), A)
# E via [A|I]
R, piv = rref([A[i] + I(3)[i] for i in range(3)]); print("[R|E] última linha:", R[2])
B = M([[1,2,-1],[2,4,-2]]); confere("reta-plano", [dot(v(1,2,-1),w) for w in (v(-2,1,0),v(1,0,1))], [0,0])
confere("nucAT B", mul(M([[2,-1]]), B), M([[0,0,0]]))
# exercícios
A1 = M([[1,2,1],[2,4,3],[3,6,4]]); print("9.1", rref(A1), rref(T(A1)))
print("9.5", rref(M([[1,2,0,3],[2,4,1,8],[1,2,1,5]])))
confere("9.5 CR", mul(M([[1,0],[2,1],[1,1]]), M([[1,2,0,3],[0,0,1,2]])), M([[1,2,0,3],[2,4,1,8],[1,2,1,5]]))
for k in (1,-2,0,2): print("9.8 k=",k, len(rref(M([[1,k,1],[k,1,1],[1,1,k]]))[1]), det(M([[1,k,1],[k,1,1],[1,1,k]])))
fim()
