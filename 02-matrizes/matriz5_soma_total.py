# Exercício 5 - Matrizes
# Calcule a soma de todos os elementos.

matriz = [
    [15, 40, 75],
    [55, 85, 30],
    [90, 10, 45],
]

soma = 0
for linha in matriz:
    for valor in linha:
        soma += valor

print("Soma de todos os elementos:", soma)
