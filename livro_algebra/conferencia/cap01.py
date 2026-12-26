import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
# receitas
confere("receitas soma", soma(v(3,2,4,1), v(2,1,1,0)), v(5,3,5,1))
confere("receita dobro", esc(2, v(3,2,4,1)), v(6,4,8,2))
confere("fig soma", soma(v(1,3), v(3,1)), v(4,4))
confere("ex soma R3", soma(v(2,-1,5), v(-3,4,0)), v(-1,3,5))
confere("fig escalar", (esc(2,v(2,1)), esc(-1,v(2,1)), esc(F(1,2),v(2,1))), (v(4,2), v(-2,-1), v(1,F(1,2))))
confere("fig diferença", sub(v(1,3), v(4,1)), v(-3,2))
confere("v-u", sub(v(4,1), v(1,3)), v(3,-2))
confere("2u-3v", sub(esc(2,v(1,0,2)), esc(3,v(0,1,-1))), v(2,-3,7))
x = esc(F(1,3), sub(v(7,-4), v(1,2))); confere("eq vetorial", x, v(2,-2))
confere("eq vetorial confere", soma(esc(3,x), v(1,2)), v(7,-4))
confere("comb (7,5)", soma(esc(3,v(2,1)), esc(1,v(1,2))), v(7,5))
def coef(u, w, b):
    D = u[0]*w[1]-u[1]*w[0]
    return D, (b[0]*w[1]-b[1]*w[0])/D, (u[0]*b[1]-u[1]*b[0])/D
confere("fórmula teo", coef(v(2,1), v(1,2), v(7,5)), (3, 3, 1))
confere("D=0", v(1,2)[0]*v(2,4)[1]-v(1,2)[1]*v(2,4)[0], 0)
# ex não dá: 2*(a+2b)=6 contra 1
confere("ponto médio", esc(F(1,2), soma(v(1,1), v(5,3))), v(3,2))
confere("um quarto", soma(v(1,1), esc(F(1,4), sub(v(5,3), v(1,1)))), v(2,F(3,2)))
g = esc(F(1,3), soma(soma(v(0,0), v(6,0)), v(3,6))); confere("baricentro", g, v(3,2))
confere("baricentro mediana", soma(v(3,6), esc(F(2,3), sub(v(3,0), v(3,6)))), v(3,2))
# exercícios
u, w = v(2,-1), v(-1,3)
confere("1.1", (soma(u,w), sub(u,w), soma(esc(3,u),esc(2,w))), (v(1,2), v(3,-4), v(4,3)))
confere("1.2", soma(sub(esc(4,v(1,0,-2,3)), esc(2,v(0,5,1,-1))), v(3,3,3,3)), v(7,-7,-7,17))
x = esc(F(-1,3), soma(v(2,-2,6), v(4,1,0))); confere("1.3", x, v(-2,F(1,3),-2))
confere("1.3 confere", sub(esc(2,x), v(4,1,0)), soma(esc(5,x), v(2,-2,6)))
confere("1.4", coef(v(1,2), v(-1,1), v(1,8)), (3, 3, 2))
confere("1.4 confere", soma(esc(3,v(1,2)), esc(2,v(-1,1))), v(1,8))
confere("1.5", soma(esc(2,v(1,3)), esc(0,v(-2,-6))), v(2,6))
# 1.6: (k,4)=c(2,k) -> k=2c, 4=ck -> k^2=8
confere("1.6", 8 == 2*4, True)
confere("1.8", soma(v(-2,1), esc(F(1,3), sub(v(4,10), v(-2,1)))), v(0,4))
fim()
