import sys, os, math; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
from fractions import Fraction as F
import itertools
def matf(A): return [[float(x) for x in r] for r in A]
def mulf(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def Tf(A): return [list(r) for r in zip(*A)]
def perto(A,B,nome):
    assert all(abs(a-b)<1e-12 for ra,rb in zip(A,B) for a,b in zip(ra,rb)), (nome,A,B)
s2,s5,s10,s3,s6=map(math.sqrt,(2,5,10,3,6))
A=M([[3,0],[4,5]]); confere("ATA", mul(T(A),A), M([[25,20],[20,25]]))
U=[[1/s10,-3/s10],[3/s10,1/s10]]; S=[[3*s5,0],[0,s5]]; V=[[1/s2,-1/s2],[1/s2,1/s2]]
perto(mulf(U,mulf(S,Tf(V))), matf(A), "svd2"); perto(mulf(Tf(U),U), [[1,0],[0,1]], "U")
print("angulo u1", math.degrees(math.atan2(3,1)))
B=M([[1,0,1],[0,1,1]]); confere("AAT", mul(B,T(B)), M([[2,1],[1,2]]))
U=[[1/s2,1/s2],[1/s2,-1/s2]]; S=[[s3,0,0],[0,1,0]]; V=[[1/s6,1/s2,1/s3],[1/s6,-1/s2,1/s3],[2/s6,0,-1/s3]]
perto(mulf(U,mulf(S,Tf(V))), matf(B), "svd23"); perto(mulf(Tf(V),V), [[1,0,0],[0,1,0],[0,0,1]], "V")
A1=[[1.5,1.5],[4.5,4.5]]; perto([[3*s5*a*b for b in (1/s2,1/s2)] for a in (1/s10,3/s10)], A1, "A1")
D=[[a-b for a,b in zip(r1,r2)] for r1,r2 in zip(matf(A),A1)]
# norma de D: maior autovalor de D^T D
DD=mulf(Tf(D),D); tr_=DD[0][0]+DD[1][1]; dt=DD[0][0]*DD[1][1]-DD[0][1]*DD[1][0]
print("||A-A1||", math.sqrt((tr_+math.sqrt(tr_**2-4*dt))/2), s5)
# exercícios
C=[[2,2],[-1,1]]; U=[[1,0],[0,-1]]; S=[[2*s2,0],[0,s2]]; V=[[1/s2,1/s2],[1/s2,-1/s2]]
perto(mulf(U,mulf(S,Tf(V))), C, "16.3"); confere("16.3 ATA", mul(T(M(C)),M(C)), M([[5,3],[3,5]]))
perto(mulf([[1,0],[0,-1]], mulf([[3,0],[0,2]], [[1,0],[0,1]])), [[3,0],[0,-2]], "16.1")
confere("16.9", sum(x*x for r in A for x in r), 50)
fim()
