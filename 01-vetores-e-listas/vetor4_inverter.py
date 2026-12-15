# Exercício 4 - Vetor (Lista)
# Gere um vetor de 8 números e inverta-o: troque o 1º com o último,
# o 2º com o penúltimo, e assim por diante.

import random

vetor = []
for i in range(8):
    vetor.append(random.randint(1, 100))

print("Vetor original: ", vetor)

# Vai só até a metade. Se fosse até o fim, desfaria as trocas.
for i in range(len(vetor) // 2):
    oposto = len(vetor) - 1 - i
    guardado = vetor[i]         # guarda o valor para não perder na troca
    vetor[i] = vetor[oposto]
    vetor[oposto] = guardado

print("Vetor invertido:", vetor)
