"""Ferramentas comuns da conferência: aritmética exata com frações (nada de ponto flutuante)."""
from fractions import Fraction as F
import math

def v(*x): return tuple(F(a) for a in x)
def soma(a, b): assert len(a) == len(b); return tuple(x + y for x, y in zip(a, b))
def esc(c, a): return tuple(F(c) * x for x in a)
def sub(a, b): return soma(a, esc(-1, b))
def dot(a, b): assert len(a) == len(b); return sum((x * y for x, y in zip(a, b)), F(0))
def norma2(a): return dot(a, a)
def cruz(u, w):
    return (u[1]*w[2]-u[2]*w[1], u[2]*w[0]-u[0]*w[2], u[0]*w[1]-u[1]*w[0])

falhas = []
def confere(nome, obtido, esperado):
    if obtido != esperado:
        falhas.append(f"{nome}: obtido {obtido}, esperado {esperado}")

def fim():
    if falhas:
        print("\n".join(falhas)); raise SystemExit(1)
    print("OK")

def M(linhas): return [[F(x) for x in l] for l in linhas]

def rref(A):
    """Forma escalonada reduzida (frações exatas). Devolve (matriz, colunas dos pivôs)."""
    A = [l[:] for l in A]; m, n = len(A), len(A[0]); r = 0; piv = []
    for c in range(n):
        p = next((i for i in range(r, m) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        A[r] = [x / A[r][c] for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]; A[i] = [x - f*y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
        if r == m: break
    return A, piv

def resolve(aum, x):
    """Confere que x satisfaz o sistema da matriz aumentada."""
    return all(sum(a*b for a, b in zip(l[:-1], x)) == l[-1] for l in aum)

def opl(A, i, j, c):
    """Operação L_i <- L_i + c L_j (índices a partir de 1); devolve nova matriz."""
    B = [l[:] for l in A]; B[i-1] = [x + F(c)*y for x, y in zip(B[i-1], B[j-1])]; return B

def mul(A, B):
    assert len(A[0]) == len(B), "tamanhos incompatíveis"
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))), F(0)) for j in range(len(B[0]))] for i in range(len(A))]
def T(A): return [list(c) for c in zip(*A)]
def msoma(A, B): return [[x+y for x, y in zip(a, b)] for a, b in zip(A, B)]
def mesc(c, A): return [[F(c)*x for x in a] for a in A]
def tr(A): return sum((A[i][i] for i in range(len(A))), F(0))
def I(n): return [[F(int(i == j)) for j in range(n)] for i in range(n)]
def pot(A, k):
    R = I(len(A))
    for _ in range(k): R = mul(R, A)
    return R
def hadamard(A, B): return [[x*y for x, y in zip(a, b)] for a, b in zip(A, B)]
def kron(A, B):
    return [[A[i][j]*B[k][l] for j in range(len(A[0])) for l in range(len(B[0]))] for i in range(len(A)) for k in range(len(B))]
def coluna(*x): return [[F(a)] for a in x]

def inversa(A):
    n = len(A); aum = [list(A[i]) + I(n)[i] for i in range(n)]
    R, piv = rref(aum)
    assert piv[:n] == list(range(n)), "singular"
    return [r[n:] for r in R]

from itertools import permutations as _perms
def inversoes(p): return sum(1 for i in range(len(p)) for j in range(i+1, len(p)) if p[i] > p[j])
def det(A):
    """Determinante pela definição (soma sobre permutações)."""
    n = len(A); s = F(0)
    for p in _perms(range(n)):
        t = F((-1)**inversoes(p))
        for i in range(n): t *= A[i][p[i]]
        s += t
    return s
def troca_coluna(A, j, b): return [[(b[i] if k == j else A[i][k]) for k in range(len(A))] for i in range(len(A))]
