# Exercício 3 - Vetor (Lista)
# Gere um vetor de 10 números e mostre-o ordenado em ordem crescente.

import random

vetor = []
for i in range(10):
    vetor.append(random.randint(1, 100))

print("Vetor original:", vetor)

vetor.sort()                    # ordena a própria lista, do menor para o maior

print("Vetor ordenado:", vetor)
