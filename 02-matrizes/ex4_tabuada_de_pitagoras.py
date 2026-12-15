# Exercício 4 - Matriz: Tabuada de Pitágoras
# Matriz 11 x 11 com "X" no canto e os números de 1 a 10 nas bordas

# Cria a matriz 11 x 11 só com zeros
m = []
for i in range(11):
    m.append([0] * 11)

# Coloca o "X" no canto e os números de 1 a 10 na linha 0 e na coluna 0
m[0][0] = "X"
for j in range(1, 11):
    m[0][j] = j
for i in range(1, 11):
    m[i][0] = i

# Preenche o interior: produto da linha pela coluna
for i in range(1, 11):
    for j in range(1, 11):
        m[i][j] = m[i][0] * m[0][j]

# Imprime alinhado, cada valor em 4 posições
for linha in m:
    for v in linha:
        print(str(v).ljust(4), end="")
    print()
