# Exercício 5 - Vetor (Lista)
# Gere um vetor S de 6 números e uma variável A.
# Mostre o produto de cada elemento de S por A.

import random

S = []
for i in range(6):
    S.append(random.randint(1, 20))

A = random.randint(1, 10)

print("Vetor S:", S)
print("Valor de A:", A)

for elemento in S:
    print(f"{elemento} x {A} = {elemento * A}")
