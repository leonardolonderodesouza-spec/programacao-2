# Exercício 1 - Matrizes
# Calcule a soma dos elementos da diagonal principal.

matriz = [
    [15, 40, 75],
    [55, 85, 30],
    [90, 10, 45],
]

# Na diagonal principal, a linha e a coluna são iguais: [0][0], [1][1], [2][2]
soma = 0
for i in range(3):
    soma += matriz[i][i]

print("Soma da diagonal principal:", soma)
