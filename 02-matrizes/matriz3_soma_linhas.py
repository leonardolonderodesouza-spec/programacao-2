# Exercício 3 - Matrizes
# Calcule a soma dos elementos de cada linha.

matriz = [
    [15, 40, 75],
    [55, 85, 30],
    [90, 10, 45],
]

for i in range(3):
    soma = 0                    # zera a soma a cada linha nova
    for j in range(3):
        soma += matriz[i][j]
    print(f"Soma da linha {i + 1}: {soma}")
