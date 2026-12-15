# Exercício 1 - Funções: Sistema Modular de Operações com Matrizes
# Cada operação do menu é uma função que recebe a matriz como parâmetro

# ===== Funções =====

def soma_diagonal_principal(matriz):
    soma = 0
    for i in range(3):
        soma += matriz[i][i]
    return soma


def soma_diagonal_secundaria(matriz):
    soma = 0
    for i in range(3):
        soma += matriz[i][2 - i]
    return soma


def mostrar_soma_linhas(matriz):
    for i in range(3):
        soma = 0
        for j in range(3):
            soma += matriz[i][j]
        print(f"Soma da linha {i + 1}: {soma}")


def mostrar_soma_colunas(matriz):
    for j in range(3):
        soma = 0
        for i in range(3):
            soma += matriz[i][j]
        print(f"Soma da coluna {j + 1}: {soma}")


def soma_total(matriz):
    soma = 0
    for linha in matriz:
        for valor in linha:
            soma += valor
    return soma


def media_total(matriz):
    return soma_total(matriz) / 9       # a matriz 3x3 tem 9 elementos


# ===== Matriz base =====

matriz = [
    [15, 40, 75],
    [55, 85, 30],
    [90, 10, 45],
]

# ===== Programa principal (menu) =====

opcao = ""

while opcao != "0":
    print("\n===== MENU DE OPERAÇÕES =====")
    print("1 - Soma da diagonal principal")
    print("2 - Soma da diagonal secundária")
    print("3 - Soma dos elementos de cada linha")
    print("4 - Soma dos elementos de cada coluna")
    print("5 - Soma de todos os elementos")
    print("6 - Média de todos os elementos")
    print("0 - Sair")

    # Fica como texto: se digitarem uma letra, cai em "opção inválida"
    opcao = input("Digite a opção desejada: ").strip()

    if opcao == "1":
        print("Soma da diagonal principal:", soma_diagonal_principal(matriz))
    elif opcao == "2":
        print("Soma da diagonal secundária:", soma_diagonal_secundaria(matriz))
    elif opcao == "3":
        mostrar_soma_linhas(matriz)
    elif opcao == "4":
        mostrar_soma_colunas(matriz)
    elif opcao == "5":
        print("Soma de todos os elementos:", soma_total(matriz))
    elif opcao == "6":
        print(f"Média de todos os elementos: {media_total(matriz):.2f}")
    elif opcao == "0":
        print("Programa encerrado.")
    else:
        print("Opção inválida. Escolha um número de 0 a 6.")
