# Exercício 2 - Matrizes
# Calcule a soma dos elementos da diagonal secundária.

matriz = [
    [15, 40, 75],
    [55, 85, 30],
    [90, 10, 45],
]

# Na diagonal secundária, linha + coluna = 2: [0][2], [1][1], [2][0]
soma = 0
for i in range(3):
    soma += matriz[i][2 - i]

print("Soma da diagonal secundária:", soma)
