import numpy as np
# ótimo de 4/x + 0,04x²: x³ = 50
x=50**(1/3); assert round(x,2)==3.68 and round(4/x+0.04*x*x+0.6,2)==2.23
# ridge 1 variável: b = Σzy/(Σz²+α)
rng=np.random.default_rng(1); z=rng.normal(size=50); y=2*z+rng.normal(size=50); a=3.0
b=np.linalg.solve(np.array([[z@z+a]]),[z@y])[0]; assert abs(b-(z@y)/(z@z+a))<1e-12
assert 1000*9//10==900
print("OK")
