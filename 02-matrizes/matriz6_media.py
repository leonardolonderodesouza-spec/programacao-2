# Exercício 6 - Matrizes
# Calcule a média de todos os elementos.

matriz = [
    [15, 40, 75],
    [55, 85, 30],
    [90, 10, 45],
]

soma = 0
quantidade = 0
for linha in matriz:
    for valor in linha:
        soma += valor
        quantidade += 1

media = soma / quantidade
print(f"Média de todos os elementos: {media:.2f}")
