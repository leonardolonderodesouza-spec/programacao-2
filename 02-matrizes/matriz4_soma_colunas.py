# Exercício 4 - Matrizes
# Calcule a soma dos elementos de cada coluna.

matriz = [
    [15, 40, 75],
    [55, 85, 30],
    [90, 10, 45],
]

# Aqui o laço de fora é o da coluna: fixa a coluna e desce pelas linhas
for j in range(3):
    soma = 0                    # zera a soma a cada coluna nova
    for i in range(3):
        soma += matriz[i][j]
    print(f"Soma da coluna {j + 1}: {soma}")
