# Exercício 1 - Vetor (Lista)
# Gere um vetor de 20 números aleatórios e encontre o menor elemento
# e a posição dele.

import random

vetor = []
for i in range(20):
    vetor.append(random.randint(1, 100))

# Começa supondo que o menor é o primeiro e compara com os outros
menor = vetor[0]
posicao = 0
for i in range(1, len(vetor)):
    if vetor[i] < menor:
        menor = vetor[i]
        posicao = i

print("Vetor:", vetor)
print(f"Menor elemento: {menor}")
print(f"Posição: {posicao} (contando a partir do 0)")
