# Exercício 3 - Matriz: preencher e consultar
# Preenche uma matriz 3 x 3, busca, altera, deleta e soma as diagonais

# Preencher com 9 inteiros lidos do teclado
m = []
for i in range(3):
    linha = []
    for j in range(3):
        linha.append(int(input(f"Valor da posição [{i}][{j}]: ")))
    m.append(linha)

# Mostrar
print("\nMatriz:")
for linha in m:
    print(linha)

# Buscar
print("\n--- Buscar ---")
i = int(input("Linha (0 a 2): "))
j = int(input("Coluna (0 a 2): "))
print(f"Valor na posição [{i}][{j}]: {m[i][j]}")

# Alterar
print("\n--- Alterar ---")
i = int(input("Linha (0 a 2): "))
j = int(input("Coluna (0 a 2): "))
x = int(input("Novo valor: "))
m[i][j] = x
for linha in m:
    print(linha)

# Deletar
print("\n--- Deletar ---")
i = int(input("Linha (0 a 2): "))
j = int(input("Coluna (0 a 2): "))
m[i][j] = None
for linha in m:
    print(linha)

# Somar as diagonais
# A posição deletada virou None, e None não pode ser somado com número.
# Por isso, se ela estiver em uma diagonal, é ignorada na soma.
soma_principal = 0
soma_secundaria = 0
for i in range(3):
    if m[i][i] is not None:
        soma_principal += m[i][i]
    if m[i][2 - i] is not None:
        soma_secundaria += m[i][2 - i]

print("\nSoma da diagonal principal:", soma_principal)
print("Soma da diagonal secundária:", soma_secundaria)
