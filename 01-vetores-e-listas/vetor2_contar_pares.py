# Exercício 2 - Vetor (Lista)
# Gere um vetor de 20 números e conte quantos valores pares existem nele.

import random

vetor = []
for i in range(20):
    vetor.append(random.randint(1, 100))

pares = 0
for numero in vetor:
    if numero % 2 == 0:         # resto 0 na divisão por 2: é par
        pares += 1

print("Vetor:", vetor)
print(f"Quantidade de pares: {pares}")
