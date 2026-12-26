import math
from itertools import combinations, permutations

print(f"5! = {math.factorial(5)}")
print(f"arranjos de 10 tomados 3 a 3: {math.perm(10, 3)}")
print(f"combinações de 10 tomadas 3 a 3: {math.comb(10, 3)}")

# conferindo por força bruta: listar e contar
letras = "ABCDEFGHIJ"
print(len(list(permutations(letras, 3))), len(list(combinations(letras, 3))))

mega = math.comb(60, 6)
print(f"Mega-Sena: {mega} jogos; P(acertar com um) = {1 / mega:.2e}")
