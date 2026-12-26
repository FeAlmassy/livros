import sys, os, math; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
from fractions import Fraction as F
Q = mesc(F(1,3), M([[1,2,2],[2,1,-2],[2,-2,1]]))  # linhas = q_i (simétrica aqui não importa)
Qc = T(Q); confere("QtQ", mul(T(Qc), Qc), I(3))
confere("coord", mul(T(Qc), coluna(3,3,0)), coluna(3,3,0))
A = M([[1,0],[1,1],[1,2]]); b = coluna(6,0,0)
confere("ATA", mul(T(A),A), M([[3,3],[3,5]])); xh = mul(inversa(mul(T(A),A)), mul(T(A),b)); confere("xh", xh, coluna(5,-3))
p = mul(A,xh); confere("p", p, coluna(5,2,-1)); e = [[b[i][0]-p[i][0]] for i in range(3)]
confere("e perp", mul(T(A), e), coluna(0,0))
P = mul(A, mul(inversa(mul(T(A),A)), T(A))); confere("P", P, mesc(F(1,6), M([[5,2,-1],[2,2,2],[-1,2,5]])))
# Gram-Schmidt em ponto flutuante
def gs(cols):
    qs=[]; R=[[0]*len(cols) for _ in cols]
    for k,a in enumerate(cols):
        v=list(a)
        for i,q in enumerate(qs):
            r=sum(x*y for x,y in zip(q,a)); R[i][k]=r; v=[x-r*y for x,y in zip(v,q)]
        n=math.sqrt(sum(x*x for x in v)); R[k][k]=n; qs.append([x/n for x in v])
    return qs,R
qs,R = gs([(1,1,0),(1,0,1),(0,1,1)])
esp=[[1/math.sqrt(2),1/math.sqrt(2),0],[1/math.sqrt(6),-1/math.sqrt(6),2/math.sqrt(6)],[-1/math.sqrt(3),1/math.sqrt(3),1/math.sqrt(3)]]
assert all(abs(a-b)<1e-12 for q,qe in zip(qs,esp) for a,b in zip(q,qe)), qs
Re=[[math.sqrt(2),1/math.sqrt(2),1/math.sqrt(2)],[0,math.sqrt(1.5),1/math.sqrt(6)],[0,0,2/math.sqrt(3)]]
assert all(abs(R[i][j]-Re[i][j])<1e-12 for i in range(3) for j in range(3)), R
# exercícios
confere("11.1", mul(T(Qc), coluna(3,0,3)), coluna(3,0,3))
print("11.3", [F(6,3)]*3, "plano", (1-2,2-2,3-2))
A5=M([[1,0],[0,1],[1,1]]); print("11.5", mesc(3, mul(A5, mul(inversa(mul(T(A5),A5)), T(A5)))))
qs,R=gs([(3,4),(2,1)]); print("11.6", qs, R)
qs,R=gs([(1,2,2),(3,3,0)]); print("11.7", qs, R)
A9=M([[1,0],[0,1],[1,1]]); b9=coluna(0,0,3); x9=mul(inversa(mul(T(A9),A9)), mul(T(A9),b9)); p9=mul(A9,x9)
e9=[b9[i][0]-p9[i][0] for i in range(3)]; print("11.9 p", p9, "e", e9, "|e|^2", sum(x*x for x in e9))
fim()
